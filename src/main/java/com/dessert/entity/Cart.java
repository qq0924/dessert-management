package com.dessert.entity;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.time.LocalDateTime;

/**
 * 🛒 购物车实体
 */
@Data
@NoArgsConstructor
@AllArgsConstructor
public class Cart {
    private Integer id;
    private Integer userId;
    private Integer productId;
    private Integer quantity;
    private LocalDateTime createTime;
    private LocalDateTime updateTime;

    /** 关联查询用：商品名称 */
    private String productName;
    /** 关联查询用：商品价格 */
    private Double productPrice;
    /** 关联查询用：商品图片 */
    private String productPhotoUrl;
    /** 小计 */
    public Double getSubtotal() {
        if (productPrice != null && quantity != null) {
            return productPrice * quantity;
        }
        return 0.0;
    }
}
