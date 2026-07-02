package com.dessert.entity;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.time.LocalDate;

@Data @NoArgsConstructor @AllArgsConstructor
public class Product {
    private Integer id;
    private String name;
    private String photoUrl;
    private Double price;
    private String descp;
    private LocalDate releaseDate;
    private Integer catId;
    private String categoryName;
    private Integer isOnSale;  // 1=上架, 0=下架

    public String getImageUrl() { return photoUrl; }
    public String getDescription() { return descp; }
    public Integer getStock() { return 0; }
    public Long getCategoryId() { return catId != null ? catId.longValue() : null; }
    public boolean getOnSale() { return isOnSale == null || isOnSale == 1; }
    public void setOnSale(boolean v) { this.isOnSale = v ? 1 : 0; }
}
