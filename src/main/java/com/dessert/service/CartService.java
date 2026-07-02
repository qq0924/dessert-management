package com.dessert.service;

import com.dessert.entity.Cart;
import com.dessert.mapper.CartMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

/**
 * 🛒 购物车服务
 */
@Service
public class CartService {

    @Autowired
    private CartMapper cartMapper;

    /** 获取用户购物车列表 */
    public List<Cart> getUserCart(Integer userId) {
        return cartMapper.selectByUserId(userId);
    }

    /** 获取购物车总商品数 */
    public int getCartCount(Integer userId) {
        List<Cart> items = cartMapper.selectByUserId(userId);
        return items.stream().mapToInt(c -> c.getQuantity() == null ? 0 : c.getQuantity()).sum();
    }

    /** 添加到购物车（如果已存在则增加数量） */
    @Transactional
    public void addToCart(Integer userId, Integer productId, Integer quantity) {
        Cart existing = cartMapper.selectByUserAndProduct(userId, productId);
        if (existing != null) {
            cartMapper.updateQuantity(existing.getId(),
                    existing.getQuantity() + (quantity != null ? quantity : 1));
        } else {
            Cart cart = new Cart();
            cart.setUserId(userId);
            cart.setProductId(productId);
            cart.setQuantity(quantity != null ? quantity : 1);
            cartMapper.insert(cart);
        }
    }

    /** 更新数量 */
    @Transactional
    public void updateQuantity(Integer id, Integer quantity) {
        cartMapper.updateQuantity(id, quantity);
    }

    /** 删除购物车项 */
    @Transactional
    public void removeItem(Integer id) {
        cartMapper.deleteById(id);
    }

    /** 清空购物车 */
    @Transactional
    public void clearCart(Integer userId) {
        cartMapper.deleteByUserId(userId);
    }
}
