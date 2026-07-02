package com.dessert.entity;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data @NoArgsConstructor @AllArgsConstructor
public class Category {
    private Integer id;
    private String name;
    private String descp;
    public String getDescription() { return descp; }
    public void setDescription(String descp) { this.descp = descp; }
    public Integer getSortOrder() { return 0; }
}