package com.dessert.mapper;

import com.dessert.entity.Product;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 商品 Mapper —— 动态SQL多条件查询
 */
@Mapper
public interface DessertMapper {

    /** 分页查询（仅上架商品，供普通用户浏览） */
    List<Product> selectPage(@Param("keyword") String keyword,
                             @Param("categoryId") Long categoryId,
                             @Param("minPrice") Double minPrice,
                             @Param("maxPrice") Double maxPrice);

    /** 管理后台分页查询（含下架商品） */
    List<Product> selectPageAdmin(@Param("keyword") String keyword,
                                  @Param("categoryId") Long categoryId,
                                  @Param("minPrice") Double minPrice,
                                  @Param("maxPrice") Double maxPrice);

    int count(@Param("keyword") String keyword,
              @Param("categoryId") Long categoryId,
              @Param("minPrice") Double minPrice,
              @Param("maxPrice") Double maxPrice);

    int countAdmin(@Param("keyword") String keyword,
                   @Param("categoryId") Long categoryId,
                   @Param("minPrice") Double minPrice,
                   @Param("maxPrice") Double maxPrice);

    Product selectById(@Param("id") Long id);

    int insert(Product product);

    int update(Product product);

    int deleteById(@Param("id") Long id);

    /** 切换上下架 */
    int toggleSale(@Param("id") Long id, @Param("isOnSale") Integer isOnSale);

    /** 统计总数 */
    int countAll();
}
