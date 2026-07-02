package com.dessert.service;

import com.dessert.entity.Cart;
import com.dessert.entity.Order;
import com.dessert.mapper.CartMapper;
import com.dessert.mapper.OrderMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.List;
import java.util.UUID;

/**
 * 📦 订单服务
 */
@Service
public class OrderService {

    @Autowired
    private OrderMapper orderMapper;

    @Autowired
    private CartMapper cartMapper;

    /** 获取用户订单列表 */
    public List<Order> getUserOrders(Integer userId) {
        return orderMapper.selectByUserId(userId);
    }

    /** 根据ID查订单 */
    public Order getById(Integer id) {
        return orderMapper.selectById(id);
    }

    /** 从购物车创建订单 */
    @Transactional
    public Order createOrder(Integer userId) {
        List<Cart> cartItems = cartMapper.selectByUserId(userId);
        if (cartItems == null || cartItems.isEmpty()) {
            return null;
        }

        // 计算总价
        double total = 0;
        for (Cart item : cartItems) {
            total += item.getSubtotal();
        }

        // 生成订单号
        String orderNo = "ORD" + LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyyyMMddHHmmss"))
                + UUID.randomUUID().toString().substring(0, 6).toUpperCase();

        Order order = new Order();
        order.setOrderNo(orderNo);
        order.setUserId(userId);
        order.setTotalPrice(total);
        order.setStatus("待付款");

        orderMapper.insert(order);

        // 清空购物车
        cartMapper.deleteByUserId(userId);

        return order;
    }

    /** 根据订单号查订单 */
    public Order getByOrderNo(String orderNo) {
        return orderMapper.selectByOrderNo(orderNo);
    }
}
