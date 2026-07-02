package com.dessert.controller;

import com.dessert.entity.Order;
import com.dessert.mapper.OrderMapper;
import com.dessert.mapper.UserMapper;
import com.dessert.service.CategoryService;
import com.dessert.service.DessertService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;

import org.springframework.web.servlet.mvc.support.RedirectAttributes;
import java.time.LocalDate;
import java.util.*;

/**
 * 🔧 管理后台控制器 — 仅 ROLE_admin
 */
@Controller
@RequestMapping("/admin")
public class AdminController {

    @Autowired
    private DessertService dessertService;

    @Autowired
    private OrderMapper orderMapper;

    @Autowired
    private UserMapper userMapper;

    @Autowired
    private CategoryService categoryService;

    /** 管理控制台看板 */
    @GetMapping("/dashboard")
    public String dashboard(Model model) {
        int totalProducts = dessertService.countAll();

        int totalUsers = userMapper.countAll();

        List<Order> allOrders = orderMapper.selectAll();
        int totalOrders = allOrders != null ? allOrders.size() : 0;

        // 近7天订单趋势（按天聚合）
        Map<LocalDate, Long> trendMap = new LinkedHashMap<>();
        LocalDate today = LocalDate.now();
        for (int i = 6; i >= 0; i--) {
            trendMap.put(today.minusDays(i), 0L);
        }
        if (allOrders != null) {
            for (Order o : allOrders) {
                if (o.getCreateTime() != null) {
                    LocalDate d = o.getCreateTime().toLocalDate();
                    if (trendMap.containsKey(d)) {
                        trendMap.put(d, trendMap.get(d) + 1);
                    }
                }
            }
        }
        List<String> trendDays = new ArrayList<>();
        List<Long> trendValues = new ArrayList<>();
        trendMap.forEach((d, v) -> {
            trendDays.add(d.toString().substring(5)); // MM-DD
            trendValues.add(v);
        });

        model.addAttribute("totalProducts", totalProducts);
        model.addAttribute("totalOrders", totalOrders);
        model.addAttribute("totalUsers", totalUsers);
        model.addAttribute("trendDays", trendDays);
        model.addAttribute("trendValues", trendValues);
        return "admin/dashboard";
    }

    /** 订单列表页 */
    @GetMapping("/order/list")
    public String orderList(Model model) {
        List<Order> orders = orderMapper.selectAll();
        model.addAttribute("orders", orders);
        return "admin/order/list";
    }

    /** 修改订单状态 */
    @PostMapping("/order/status")
    public String updateStatus(@RequestParam Integer id,
                               @RequestParam String status,
                               RedirectAttributes ra) {
        orderMapper.updateStatus(id, status);
        ra.addFlashAttribute("message", "✨ 订单状态已更新为：「" + status + "」");
        return "redirect:/admin/order/list";
    }
}
