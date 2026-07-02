package com.dessert.service;

import com.dessert.entity.User;
import com.dessert.mapper.UserMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

/**
 * 用户服务
 */
@Service
public class UserService {

    @Autowired
    private UserMapper userMapper;

    @Autowired
    private PasswordEncoder passwordEncoder;

    @Transactional
    public boolean register(User user) {
        if (userMapper.countByUsername(user.getUsername()) > 0) {
            return false;
        }
        // 使用 {noop} 前缀标识明文密码
        user.setPassword("{noop}" + user.getPassword());
        user.setActive(1);
        userMapper.insertUser(user);
        Integer normalRoleId = userMapper.getRoleIdByName("ROLE_normal");
        if (normalRoleId != null) {
            userMapper.insertUserRole(user.getId().longValue(), normalRoleId.longValue());
        }
        return true;
    }

    public User findByUsername(String username) {
        return userMapper.findByUsername(username);
    }

    public boolean isUsernameExists(String username) {
        return userMapper.countByUsername(username) > 0;
    }
}