package com.dessert.entity;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.time.LocalDateTime;

/**
 * 📦 订单实体
 */
@Data
@NoArgsConstructor
@AllArgsConstructor
public class Order {
    private Integer id;
    private String orderNo;
    private Integer userId;
    private Double totalPrice;
    private String status;
    private LocalDateTime createTime;

    /** 关联查询用：用户名 */
    private String username;
}
