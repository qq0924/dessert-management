package com.dessert.entity;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.util.List;

@Data @NoArgsConstructor @AllArgsConstructor
public class User {
    private Integer id;
    private String username;
    private String password;
    private Integer active;
    private List<Role> roles;
    public boolean getEnabled() { return active != null && active == 1; }
}