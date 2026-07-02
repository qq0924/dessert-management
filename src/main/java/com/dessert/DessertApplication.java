package com.dessert;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.autoconfigure.data.redis.RedisAutoConfiguration;
import org.springframework.boot.autoconfigure.data.redis.RedisRepositoriesAutoConfiguration;
import org.springframework.cache.annotation.EnableCaching;

/**
 * 智慧商品信息管理系统 - 启动类
 * Redis 为可选组件，未安装时自动降级为内存缓存
 */
@SpringBootApplication(exclude = {
    RedisAutoConfiguration.class,
    RedisRepositoriesAutoConfiguration.class
})
@EnableCaching
public class DessertApplication {
    public static void main(String[] args) {
        SpringApplication.run(DessertApplication.class, args);
        System.out.println("========================================");
        System.out.println("  智慧商品信息管理系统 启动成功！");
        System.out.println("  访问地址：http://localhost:8080");
        System.out.println("  管理员账号：admin / 123456");
        System.out.println("  普通用户：bob / 123456");
        System.out.println("========================================");
    }
}