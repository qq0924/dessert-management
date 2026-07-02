package com.dessert.controller;

import com.dessert.entity.Cart;
import com.dessert.entity.Order;
import com.dessert.entity.User;
import com.dessert.service.CartService;
import com.dessert.service.OrderService;
import com.dessert.service.UserService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.security.core.userdetails.UserDetails;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * 🛒 购物车控制器
 */
@Controller
@RequestMapping("/cart")
public class CartController {

    @Autowired
    private CartService cartService;

    @Autowired
    private OrderService orderService;

    @Autowired
    private UserService userService;

    /** 从 SecurityContext 获取当前登录用户ID */
    private Integer getCurrentUserId() {
        Authentication auth = SecurityContextHolder.getContext().getAuthentication();
        if (auth != null && auth.getPrincipal() instanceof UserDetails) {
            String username = ((UserDetails) auth.getPrincipal()).getUsername();
            User user = userService.findByUsername(username);
            return user != null ? user.getId() : null;
        }
        return null;
    }

    /** 购物车列表页 */
    @GetMapping("/list")
    public String list(Model model,
                       @RequestParam(required = false) String keyword) {
        Integer userId = getCurrentUserId();
        if (userId == null) {
            return "redirect:/login";
        }
        List<Cart> cartItems = cartService.getUserCart(userId);
        if (keyword != null && !keyword.isEmpty()) {
            cartItems = cartItems.stream()
                    .filter(c -> c.getProductName() != null &&
                                 c.getProductName().contains(keyword))
                    .toList();
        }
        model.addAttribute("cartItems", cartItems);
        model.addAttribute("userId", userId);
        return "cart/list";
    }

    /** 添加到购物车 */
    @PostMapping("/add")
    public String add(@RequestParam Integer productId,
                      @RequestParam(defaultValue = "1") Integer quantity,
                      RedirectAttributes ra) {
        Integer userId = getCurrentUserId();
        if (userId == null) {
            ra.addFlashAttribute("error", "请先登录~ ✨");
            return "redirect:/login";
        }
        cartService.addToCart(userId, productId, quantity);
        ra.addFlashAttribute("message", "✨ 已添加到购物车！");
        return "redirect:/cart/list";
    }

    /** Ajax添加购物车（返回JSON） */
    @PostMapping("/addAjax")
    @ResponseBody
    public Map<String, Object> addAjax(@RequestParam Integer productId,
                                        @RequestParam(defaultValue = "1") Integer quantity) {
        Map<String, Object> result = new HashMap<>();
        Integer userId = getCurrentUserId();
        if (userId == null) {
            result.put("success", false);
            result.put("message", "请先登录~ ✨");
            return result;
        }
        cartService.addToCart(userId, productId, quantity);
        int count = cartService.getCartCount(userId);
        result.put("success", true);
        result.put("message", "✨ 已添加到购物车！");
        result.put("cartCount", count);
        return result;
    }

    /** 更新数量 */
    @PostMapping("/update")
    public String update(@RequestParam Integer id,
                         @RequestParam Integer quantity,
                         RedirectAttributes ra) {
        cartService.updateQuantity(id, quantity);
        ra.addFlashAttribute("message", "✨ 数量已更新~");
        return "redirect:/cart/list";
    }

    /** 删除购物车项 */
    @GetMapping("/remove/{id}")
    public String remove(@PathVariable Integer id,
                         RedirectAttributes ra) {
        cartService.removeItem(id);
        ra.addFlashAttribute("message", "🗑️ 已移出购物车");
        return "redirect:/cart/list";
    }

    /** 清空购物车 */
    @GetMapping("/clear")
    public String clear(RedirectAttributes ra) {
        Integer userId = getCurrentUserId();
        if (userId != null) cartService.clearCart(userId);
        ra.addFlashAttribute("message", "🗑️ 购物车已清空");
        return "redirect:/cart/list";
    }

    /** 提交订单 */
    @PostMapping("/checkout")
    public String checkout(RedirectAttributes ra) {
        Integer userId = getCurrentUserId();
        if (userId == null) {
            ra.addFlashAttribute("error", "请先登录~ ✨");
            return "redirect:/login";
        }
        Order order = orderService.createOrder(userId);
        if (order == null) {
            ra.addFlashAttribute("error", "购物车是空的哦~ 🛒");
        } else {
            ra.addFlashAttribute("message",
                    "✨ 下单成功！订单号：" + order.getOrderNo() +
                    "，总金额：¥" + String.format("%.2f", order.getTotalPrice()));
        }
        return "redirect:/cart/list";
    }
}
