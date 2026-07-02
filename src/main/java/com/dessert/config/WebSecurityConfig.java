package com.dessert.config;

import com.dessert.security.CustomUserDetailsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.config.annotation.authentication.builders.AuthenticationManagerBuilder;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.annotation.web.configuration.EnableWebSecurity;
import org.springframework.security.config.annotation.web.configuration.WebSecurityConfigurerAdapter;
import org.springframework.security.crypto.password.PasswordEncoder;

/**
 * Spring Security 安全配置 —— 自定义认证 + URL权限拦截
 */
@Configuration
@EnableWebSecurity
public class WebSecurityConfig extends WebSecurityConfigurerAdapter {

    @Autowired
    private CustomUserDetailsService userDetailsService;

    @Autowired
    private PasswordEncoder passwordEncoder;

    @Override
    protected void configure(AuthenticationManagerBuilder auth) throws Exception {
        auth.userDetailsService(userDetailsService).passwordEncoder(passwordEncoder);
    }

    @Override
    protected void configure(HttpSecurity http) throws Exception {
        http
            .authorizeRequests()
                // 静态资源放行
                .antMatchers("/css/**", "/js/**", "/img/**", "/images/**", "/favicon.ico").permitAll()
                // 注册相关放行
                .antMatchers("/register", "/register/**").permitAll()
                .antMatchers("/api/check-username").permitAll()
                // H2控制台放行
                .antMatchers("/h2-console/**").permitAll()
                // 管理后台：仅管理员
                .antMatchers("/admin/**").hasAuthority("ROLE_admin")
                // 购物车：所有登录用户可访问
                .antMatchers("/cart/**").authenticated()
                // 分类管理仅管理员可访问
                .antMatchers("/category/**").hasAuthority("ROLE_admin")
                // 商品添加/编辑/删除/上下架仅管理员
                .antMatchers("/dessert/add", "/dessert/edit/**", "/dessert/delete/**", "/dessert/toggle/**").hasAuthority("ROLE_admin")
                // 其余需登录
                .anyRequest().authenticated()
            .and()
            .formLogin()
                .loginPage("/login")
                .loginProcessingUrl("/login")
                .defaultSuccessUrl("/index", true)
                .failureUrl("/login?error=true")
                .permitAll()
            .and()
            .logout()
                .logoutUrl("/logout")
                .logoutSuccessUrl("/login?logout=true")
                .invalidateHttpSession(true)
                .deleteCookies("JSESSIONID")
                .permitAll()
            .and()
            .exceptionHandling()
                .accessDeniedPage("/error/403")
            .and()
            .csrf().disable()
            .headers().frameOptions().sameOrigin();
    }
}