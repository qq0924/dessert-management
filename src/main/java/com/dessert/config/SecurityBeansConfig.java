package com.dessert.config;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.DelegatingPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;

import java.util.HashMap;
import java.util.Map;

/**
 * 安全 Bean 配置 —— 支持 {noop} 明文 + {bcrypt} 加密
 */
@Configuration
public class SecurityBeansConfig {

    @Bean
    public PasswordEncoder passwordEncoder() {
        // 使用委托编码器：{noop} 明文, {bcrypt} BCrypt
        Map<String, PasswordEncoder> encoders = new HashMap<>();
        encoders.put("noop", org.springframework.security.crypto.password.NoOpPasswordEncoder.getInstance());
        encoders.put("bcrypt", new BCryptPasswordEncoder());
        DelegatingPasswordEncoder encoder = new DelegatingPasswordEncoder("noop", encoders);
        // 无前缀时默认用 noop
        encoder.setDefaultPasswordEncoderForMatches(
                org.springframework.security.crypto.password.NoOpPasswordEncoder.getInstance());
        return encoder;
    }
}