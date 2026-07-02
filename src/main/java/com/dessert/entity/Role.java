package com.dessert.entity;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data @NoArgsConstructor @AllArgsConstructor
public class Role {
    private Integer id;
    private String role;
    public String getRoleName() { return role; }
}