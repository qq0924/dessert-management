package com.dessert.mapper;

import com.dessert.entity.User;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

/**
 * 用户 Mapper
 */
@Mapper
public interface UserMapper {

    User findByUsername(@Param("username") String username);

    int insertUser(User user);

    int insertUserRole(@Param("userId") Long userId, @Param("roleId") Long roleId);

    int countByUsername(@Param("username") String username);

    Integer getRoleIdByName(@Param("roleName") String roleName);

    int countAll();
}