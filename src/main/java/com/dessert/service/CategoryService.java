package com.dessert.service;

import com.dessert.entity.Category;
import com.dessert.mapper.CategoryMapper;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataAccessException;
import org.springframework.data.redis.core.RedisTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.TimeUnit;

/**
 * 分类服务 —— Redis 分布式缓存 + 内存降级
 */
@Service
public class CategoryService {

    private static final Logger log = LoggerFactory.getLogger(CategoryService.class);
    private static final String CACHE_KEY = "category:all";
    private static final long CACHE_TTL = 30;

    @Autowired
    private CategoryMapper categoryMapper;

    @Autowired(required = false)
    private RedisTemplate<String, Object> redisTemplate;

    /** 内存缓存（Redis不可用时降级） */
    private final Map<String, CacheEntry> memoryCache = new ConcurrentHashMap<>();

    private String lastCacheStatus = "初始化中...";
    private boolean redisAvailable = false;
    private boolean redisChecked = false;

    public String getCacheStatus() {
        return lastCacheStatus;
    }

    private boolean isRedisAvailable() {
        if (redisChecked) return redisAvailable;
        redisChecked = true;
        if (redisTemplate == null) {
            redisAvailable = false;
            return false;
        }
        try {
            redisTemplate.getConnectionFactory().getConnection().ping();
            redisAvailable = true;
        } catch (Exception e) {
            redisAvailable = false;
        }
        return redisAvailable;
    }

    @SuppressWarnings("unchecked")
    public List<Category> getAll() {
        StringBuilder status = new StringBuilder();

        // 步骤1: 先查缓存
        if (isRedisAvailable()) {
            try {
                Object cached = redisTemplate.opsForValue().get(CACHE_KEY);
                if (cached instanceof List) {
                    status.append("✅ Redis缓存命中 — 直接从Redis读取，未访问数据库");
                    log.info("Redis缓存命中 - 分类列表");
                    lastCacheStatus = status.toString();
                    return (List<Category>) cached;
                }
            } catch (DataAccessException e) {
                log.warn("Redis异常: {}", e.getMessage());
            }
        } else {
            CacheEntry entry = memoryCache.get(CACHE_KEY);
            if (entry != null && !entry.isExpired()) {
                status.append("✅ 内存缓存命中(模拟Redis) — 未访问数据库");
                log.info("内存缓存命中");
                lastCacheStatus = status.toString();
                return entry.data;
            }
        }

        // 步骤2: 缓存未命中，查数据库
        status.append("⚠️ 缓存未命中 → 💾 查询数据库获取分类列表");
        log.info("缓存未命中，查询数据库");
        List<Category> categories = categoryMapper.selectAll();

        // 步骤3: 写入缓存
        if (categories != null && !categories.isEmpty()) {
            if (isRedisAvailable()) {
                try {
                    redisTemplate.opsForValue().set(CACHE_KEY, categories, CACHE_TTL, TimeUnit.MINUTES);
                    status.append(" → ✅ 已写入Redis缓存(TTL:").append(CACHE_TTL).append("分钟)");
                    log.info("写入Redis缓存 TTL:{}min", CACHE_TTL);
                } catch (DataAccessException e) {
                    log.warn("写入Redis失败: {}", e.getMessage());
                }
            } else {
                memoryCache.put(CACHE_KEY, new CacheEntry(categories, CACHE_TTL));
                status.append(" → ✅ 已写入内存缓存(TTL:").append(CACHE_TTL).append("分钟)");
                log.info("写入内存缓存 TTL:{}min", CACHE_TTL);
            }
        }

        lastCacheStatus = status.toString();
        return categories;
    }

    public Category getById(Long id) {
        return categoryMapper.selectById(id);
    }

    @Transactional
    public void add(Category category) {
        categoryMapper.insert(category);
        clearCache();
    }

    @Transactional
    public void update(Category category) {
        categoryMapper.update(category);
        clearCache();
    }

    @Transactional
    public void delete(Long id) {
        categoryMapper.deleteById(id);
        clearCache();
    }

    private void clearCache() {
        if (isRedisAvailable()) {
            try {
                redisTemplate.delete(CACHE_KEY);
            } catch (DataAccessException e) {
                log.debug("Redis清除失败");
            }
        } else {
            memoryCache.remove(CACHE_KEY);
        }
        lastCacheStatus = "🔄 数据已变更，缓存已清除（下次查询将回源数据库）";
        log.info("缓存已清除 — 数据变更触发");
    }

    private static class CacheEntry {
        final List<Category> data;
        final long expireTime;

        CacheEntry(List<Category> data, long ttlMinutes) {
            this.data = data;
            this.expireTime = System.currentTimeMillis() + ttlMinutes * 60 * 1000;
        }

        boolean isExpired() {
            return System.currentTimeMillis() > expireTime;
        }
    }
}