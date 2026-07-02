package com.dessert.service;

import com.dessert.entity.Product;
import com.dessert.mapper.DessertMapper;
import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.cache.annotation.CacheEvict;
import org.springframework.cache.annotation.CachePut;
import org.springframework.cache.annotation.Cacheable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

/**
 * 商品服务 —— PageHelper分页 + 声明式缓存
 */
@Service
public class DessertService {

    @Autowired
    private DessertMapper dessertMapper;

    /** 前台：仅上架商品分页 */
    public PageInfo<Product> getPage(String keyword, Long categoryId,
                                      Double minPrice, Double maxPrice,
                                      int page, int pageSize) {
        PageHelper.startPage(page, pageSize);
        return new PageInfo<>(dessertMapper.selectPage(keyword, categoryId, minPrice, maxPrice));
    }

    /** 管理后台：全部商品分页 */
    public PageInfo<Product> getPageAdmin(String keyword, Long categoryId,
                                           Double minPrice, Double maxPrice,
                                           int page, int pageSize) {
        PageHelper.startPage(page, pageSize);
        return new PageInfo<>(dessertMapper.selectPageAdmin(keyword, categoryId, minPrice, maxPrice));
    }

    @Cacheable(value = "product", key = "#id")
    public Product getById(Long id) {
        return dessertMapper.selectById(id);
    }

    @Transactional
    public void add(Product product) {
        dessertMapper.insert(product);
    }

    @CachePut(value = "product", key = "#product.id")
    @Transactional
    public Product update(Product product) {
        dessertMapper.update(product);
        return dessertMapper.selectById(product.getId().longValue());
    }

    @CacheEvict(value = "product", key = "#id")
    @Transactional
    public void delete(Long id) {
        dessertMapper.deleteById(id);
    }

    /** 切换上下架 */
    @CacheEvict(value = "product", key = "#id")
    @Transactional
    public void toggleSale(Long id, boolean onSale) {
        dessertMapper.toggleSale(id, onSale ? 1 : 0);
    }

    /** 总商品数 */
    public int countAll() {
        return dessertMapper.countAll();
    }
}
