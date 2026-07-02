package com.dessert.mapper;

import com.dessert.entity.Order;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 📦 订单 Mapper
 */
@Mapper
public interface OrderMapper {

    /** 查询全部订单（管理后台） */
    List<Order> selectAll();

    /** 查询用户订单列表 */
    List<Order> selectByUserId(@Param("userId") Integer userId);

    /** 根据订单号查询 */
    Order selectByOrderNo(@Param("orderNo") String orderNo);

    /** 根据ID查询 */
    Order selectById(@Param("id") Integer id);

    /** 创建订单 */
    int insert(Order order);

    /** 更新订单状态 */
    int updateStatus(@Param("id") Integer id,
                     @Param("status") String status);
}
