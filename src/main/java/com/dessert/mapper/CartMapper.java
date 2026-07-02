package com.dessert.mapper;

import com.dessert.entity.Cart;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 🛒 购物车 Mapper
 */
@Mapper
public interface CartMapper {

    /** 查询用户购物车列表（连表查商品信息） */
    List<Cart> selectByUserId(@Param("userId") Integer userId);

    /** 根据用户和商品查购物车项（用于去重） */
    Cart selectByUserAndProduct(@Param("userId") Integer userId,
                                @Param("productId") Integer productId);

    /** 根据ID查询 */
    Cart selectById(@Param("id") Integer id);

    /** 添加到购物车 */
    int insert(Cart cart);

    /** 更新数量 */
    int updateQuantity(@Param("id") Integer id,
                       @Param("quantity") Integer quantity);

    /** 删除购物车项 */
    int deleteById(@Param("id") Integer id);

    /** 清空用户购物车 */
    int deleteByUserId(@Param("userId") Integer userId);
}
