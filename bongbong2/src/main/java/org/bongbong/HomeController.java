package org.bongbong;

import java.util.Enumeration;
import java.util.HashMap;
import java.util.Locale;

import javax.servlet.http.HttpServletRequest;

import org.json.JSONArray;
import org.json.JSONObject;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.ResponseBody;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

@Controller
public class HomeController {
	
	@Autowired
	LoginService loginService;
	
	@Autowired
	MonitoringService monitoringService;
	
	@GetMapping(value = "/main")
	public String main(HttpServletRequest request, Locale locale, Model model) {
		Object loginYn = request.getSession().getAttribute("loginYN");
		
		if(loginYn != null && loginYn == "Y") {
			return "main_new";
			
		} else {
			return "redirect:/";
			
		}
	
	}
	
	@GetMapping(value = "/")
	public String login(HttpServletRequest request, Locale locale, Model model) {
		Object loginYn = request.getSession().getAttribute("loginYN");
		
		if(loginYn != null && loginYn == "Y") {
			return "redirect:/monitoring";
			
		} else {
			return "login_new";
			
		}
	
	}
	
	@GetMapping(value = "/logout")
	public String loginout(HttpServletRequest request, Locale locale, Model model) {
		request.getSession().removeAttribute("loginYN");
		request.getSession().removeAttribute("user_key");
		request.getSession().removeAttribute("user_nm");
		request.getSession().removeAttribute("user_id");
		
		return "redirect:/";
	
	}
	
	@GetMapping(value = "/profile")
	public String profile(HttpServletRequest request, Locale locale, Model model) {
		Enumeration enumber = request.getParameterNames(); 
		HashMap params = new HashMap(); 
		HashMap returnMap = new HashMap<String, String>(); 
		String rs = "9999";
		String user_key = "";
		String user_nm = "";
		String user_id = (String)request.getSession().getAttribute("user_id");
		
		while (enumber.hasMoreElements()){ 
			String key = enumber.nextElement().toString(); 
			String value = request.getParameter(key);
				
			params.put(key, value);
				
		}
		
		params.put("user_id", user_id);
		String editYN = (params.get("edit_YN") != null) ? (String) params.get("edit_YN") : "N";
		
		try {
			returnMap = loginService.selectUser(params);
			
			model.addAttribute("user_info", returnMap);
			model.addAttribute("edit_YN", editYN);
			
		} catch(Exception e){
			e.printStackTrace();
			
		}
		
		return "profile";
	
	}
	
	@PostMapping(value = "/updateProfile")
	public String updateProfile(HttpServletRequest request, Locale locale, Model model, RedirectAttributes redirectAttributes) {
		Enumeration enumber = request.getParameterNames(); 
		HashMap params = new HashMap(); 
		HashMap returnMap = new HashMap<String, String>(); 
		String rs = "9999";
		String user_key = "";
		String user_nm = "";
		String user_id = (String)request.getSession().getAttribute("user_id");
		
		while (enumber.hasMoreElements()){ 
			String key = enumber.nextElement().toString(); 
			String value = request.getParameter(key);
				
			params.put(key, value);
				
		}
		
		params.put("user_id", user_id);
		
		try {
			returnMap = loginService.updateUser(params);
			redirectAttributes.addAttribute("edit_YN", "Y");
			
		} catch(Exception e){
			e.printStackTrace();
			
		}
		
		return "redirect:/profile";
	
	}
	
	@ResponseBody
	@PostMapping(value = "/loginProc.do")
	public String loginProc(HttpServletRequest request, Locale locale, Model model) {
		Enumeration enumber = request.getParameterNames(); 
		HashMap params = new HashMap(); 
		HashMap returnMap = new HashMap<String, String>(); 
		String rs = "9999";
		String user_key = "";
		String user_nm = "";
		String user_id = "";
		
		while (enumber.hasMoreElements()){ 
			String key = enumber.nextElement().toString(); 
			String value = request.getParameter(key);
				
			params.put(key, value);
				
		}
		
		try {
			returnMap = loginService.submitUser(params);
			
			rs = (String)returnMap.get("code");
			user_key = (String)returnMap.get("user_key");
			user_nm = (String)returnMap.get("user_nm");
			user_id = (String)returnMap.get("user_id");
			
			
			if("0000".equals(rs)) {
				request.getSession().setAttribute("loginYN", "Y");
				request.getSession().setAttribute("user_key", user_key);
				request.getSession().setAttribute("user_nm", user_nm);
				request.getSession().setAttribute("user_id", user_id);
				
			} else {
				request.getSession().setAttribute("loginYN", "N");
				
			}
			
		} catch(Exception e){
			e.printStackTrace();
			
		}
		
		return rs;
	
	}
	
	@GetMapping(value = "/monitoring")
	public String monitoring(HttpServletRequest request, Locale locale, Model model) {
		Object loginYn = request.getSession().getAttribute("loginYN");
		JSONArray returnArray = new JSONArray();
		String returnUrl = "";
		String user_key = (String)request.getSession().getAttribute("user_key");
		
		Enumeration enumber = request.getParameterNames(); 
		HashMap params = new HashMap(); 
		JSONObject rsJson = new JSONObject();
		
		while (enumber.hasMoreElements()){ 
			String key = enumber.nextElement().toString(); 
			String value = request.getParameter(key);
				
			params.put(key, value);
				
		}
		
		String delYN = (params.get("del_YN") != null) ? (String) params.get("del_YN") : "N";
		String newYN = (params.get("new_YN") != null) ? (String) params.get("new_YN") : "N";
		
		if(loginYn != null && loginYn == "Y") {
			try {
				returnArray = monitoringService.deviceInfo(user_key);
				model.addAttribute("jsonArray", returnArray);
				model.addAttribute("user_key", user_key);
				model.addAttribute("del_YN", delYN);
				model.addAttribute("new_YN", newYN);
				
				returnUrl = "monitoring";
				
			} catch(Exception e){
				e.printStackTrace();
				
			}
			
		} else {
			returnUrl = "redirect:/";
			
		}
		
		return returnUrl;
	
	}
	
	@GetMapping(value = "/notification")
	public String notification(HttpServletRequest request, Locale locale, Model model) {
		Object loginYn = request.getSession().getAttribute("loginYN");
		JSONArray returnArray = new JSONArray();
		String returnUrl = "";
		String user_key = (String)request.getSession().getAttribute("user_key");
		
		Enumeration enumber = request.getParameterNames(); 
		HashMap params = new HashMap(); 
		
		while (enumber.hasMoreElements()){ 
			String key = enumber.nextElement().toString(); 
			String value = request.getParameter(key);
				
			params.put(key, value);
				
		}
		
		String delYN = (params.get("del_YN") != null) ? (String) params.get("del_YN") : "N";
		
		if(loginYn != null && loginYn == "Y") {
			try {
				returnArray = monitoringService.notification(user_key);
				model.addAttribute("jsonArray", returnArray);
				model.addAttribute("user_key", user_key);
				model.addAttribute("del_YN", delYN);
				
				returnUrl = "notification";
				
			} catch(Exception e){
				e.printStackTrace();
				
			}
			
		} else {
			returnUrl = "redirect:/";
			
		}
		
		return returnUrl;
	
	}
	
	@GetMapping(value = "/editDevice")
	public String editDevice(HttpServletRequest request, Locale locale, Model model) throws Exception {
		Enumeration enumber = request.getParameterNames(); 
		HashMap params = new HashMap(); 
		JSONObject rsJson = new JSONObject();
		Object loginYn = request.getSession().getAttribute("loginYN");
		String returnUrl = "";
		String user_key = (String)request.getSession().getAttribute("user_key");
		
		
		while (enumber.hasMoreElements()){ 
			String key = enumber.nextElement().toString(); 
			String value = request.getParameter(key);
				
			params.put(key, value);
				
		}
		
		String editYN = (params.get("edit_YN") != null) ? (String) params.get("edit_YN") : "N";
		
		
		params.put("user_key", user_key);
		
		if(loginYn != null && loginYn == "Y") {
			try {
				rsJson = monitoringService.editDevice(params);
				model.addAttribute("jsonObj", rsJson);
				model.addAttribute("user_key", user_key);
				model.addAttribute("edit_YN", editYN);
				
				returnUrl = "/editDevice";
				
			} catch(Exception e){
				e.printStackTrace();
				
			}
			
		} else {
			returnUrl = "redirect:/";
			
		}
		
		return returnUrl;
	
	}
	
	@PostMapping(value = "/editProc.do")
	public String editProc(HttpServletRequest request, Locale locale, Model model, RedirectAttributes redirectAttributes) {
		Enumeration enumber = request.getParameterNames(); 
		HashMap params = new HashMap(); 
		JSONObject rsJson = new JSONObject();
		Object loginYn = request.getSession().getAttribute("loginYN");
		String returnUrl = "";
		String user_key = (String)request.getSession().getAttribute("user_key");
		
		
		while (enumber.hasMoreElements()){ 
			String key = enumber.nextElement().toString(); 
			String value = request.getParameter(key);
				
			params.put(key, value);
				
		}
		
		params.put("user_key", user_key);
		
		if(loginYn != null && loginYn == "Y") {
			try {
				rsJson = monitoringService.updateDevice(params);
				redirectAttributes.addAttribute("id", (String)params.get("id"));
				redirectAttributes.addAttribute("edit_YN", "Y");
				
				returnUrl = "redirect:/editDevice";
				
			} catch(Exception e){
				e.printStackTrace();
				
			}
			
		} else {
			returnUrl = "redirect:/";
			
		}
		
		return returnUrl;
	
	}
	
	@GetMapping(value = "/delDevice")
	public String delDevice(HttpServletRequest request, Locale locale, Model model, RedirectAttributes redirectAttributes) throws Exception {
		Enumeration enumber = request.getParameterNames(); 
		HashMap params = new HashMap(); 
		JSONObject rsJson = new JSONObject();
		Object loginYn = request.getSession().getAttribute("loginYN");
		String returnUrl = "";
		String user_key = (String)request.getSession().getAttribute("user_key");
		
		
		while (enumber.hasMoreElements()){ 
			String key = enumber.nextElement().toString(); 
			String value = request.getParameter(key);
				
			params.put(key, value);
				
		}
		
		params.put("user_key", user_key);
		
		if(loginYn != null && loginYn == "Y") {
			try {
				rsJson = monitoringService.deleteDevice(params);
				redirectAttributes.addAttribute("del_YN", "Y");
				
				returnUrl = "redirect:/monitoring";
				
			} catch(Exception e){
				e.printStackTrace();
				
			}
			
		} else {
			returnUrl = "redirect:/";
			
		}
		
		return returnUrl;
	
	}
	
	@GetMapping(value = "/newDevice")
	public String newDevice(HttpServletRequest request, Locale locale, Model model) throws Exception {
		Object loginYn = request.getSession().getAttribute("loginYN");
		String returnUrl = "";
		
		if(loginYn != null && loginYn == "Y") {
			try {
				returnUrl = "/newDevice";
				
			} catch(Exception e){
				e.printStackTrace();
				
			}
			
		} else {
			returnUrl = "redirect:/";
			
		}
		
		return returnUrl;
	
	}
	
	@PostMapping(value = "/newDeviceProc.do")
	public String newDeviceProc(HttpServletRequest request, Locale locale, Model model, RedirectAttributes redirectAttributes) {
		Enumeration enumber = request.getParameterNames(); 
		HashMap params = new HashMap(); 
		JSONObject rsJson = new JSONObject();
		Object loginYn = request.getSession().getAttribute("loginYN");
		String returnUrl = "";
		String user_key = (String)request.getSession().getAttribute("user_key");
		
		
		while (enumber.hasMoreElements()){ 
			String key = enumber.nextElement().toString(); 
			String value = request.getParameter(key);
				
			params.put(key, value);
				
		}
		
		params.put("user_key", user_key);
		
		if(loginYn != null && loginYn == "Y") {
			try {
				rsJson = monitoringService.newDevice(params);
				redirectAttributes.addAttribute("new_YN", "Y");
				
				returnUrl = "redirect:/monitoring";
				
			} catch(Exception e){
				e.printStackTrace();
				
			}
			
		} else {
			returnUrl = "redirect:/";
			
		}
		
		return returnUrl;
	
	}
	
	@GetMapping(value = "/rule")
	public String rule(HttpServletRequest request, Locale locale, Model model) {
		Object loginYn = request.getSession().getAttribute("loginYN");
		JSONArray returnArray = new JSONArray();
		String returnUrl = "";
		String user_key = (String)request.getSession().getAttribute("user_key");
		
		Enumeration enumber = request.getParameterNames(); 
		HashMap params = new HashMap(); 
		JSONObject rsJson = new JSONObject();
		
		while (enumber.hasMoreElements()){ 
			String key = enumber.nextElement().toString(); 
			String value = request.getParameter(key);
				
			params.put(key, value);
				
		}
		
		String delYN = (params.get("del_YN") != null) ? (String) params.get("del_YN") : "N";
		String newYN = (params.get("new_YN") != null) ? (String) params.get("new_YN") : "N";
		String editYN = (params.get("edit_YN") != null) ? (String) params.get("edit_YN") : "N";
		
		if(loginYn != null && loginYn == "Y") {
			try {
				returnArray = monitoringService.ruleInfo(user_key);
				model.addAttribute("jsonArray", returnArray);
				model.addAttribute("user_key", user_key);
				model.addAttribute("del_YN", delYN);
				model.addAttribute("new_YN", newYN);
				model.addAttribute("edit_YN", editYN);
				
				returnUrl = "rule";
				
			} catch(Exception e){
				e.printStackTrace();
				
			}
			
		} else {
			returnUrl = "redirect:/";
			
		}
		
		return returnUrl;
	
	}
	
	@GetMapping(value = "/editRule")
	public String editrule(HttpServletRequest request, Locale locale, Model model) throws Exception {
		Enumeration enumber = request.getParameterNames(); 
		HashMap params = new HashMap(); 
		JSONObject rsJson = new JSONObject();
		Object loginYn = request.getSession().getAttribute("loginYN");
		String returnUrl = "";
		String user_key = (String)request.getSession().getAttribute("user_key");
		
		
		while (enumber.hasMoreElements()){ 
			String key = enumber.nextElement().toString(); 
			String value = request.getParameter(key);
				
			params.put(key, value);
				
		}
		
		params.put("user_key", user_key);
		
		if(loginYn != null && loginYn == "Y") {
			try {
				rsJson = monitoringService.editRule(params);
				model.addAttribute("jsonObj", rsJson);
				model.addAttribute("user_key", user_key);
				
				returnUrl = "/editRule";
				
			} catch(Exception e){
				e.printStackTrace();
				
			}
			
		} else {
			returnUrl = "redirect:/";
			
		}
		
		return returnUrl;
	
	}
	
	@PostMapping(value = "/editRuleProc.do")
	public String editruleProc(HttpServletRequest request, Locale locale, Model model, RedirectAttributes redirectAttributes) {
		Enumeration enumber = request.getParameterNames(); 
		HashMap params = new HashMap(); 
		JSONObject rsJson = new JSONObject();
		Object loginYn = request.getSession().getAttribute("loginYN");
		String returnUrl = "";
		String user_key = (String)request.getSession().getAttribute("user_key");
		
		
		while (enumber.hasMoreElements()){ 
			String key = enumber.nextElement().toString(); 
			String value = request.getParameter(key);
				
			params.put(key, value);
				
		}
		
		params.put("user_key", user_key);
		
		if(loginYn != null && loginYn == "Y") {
			try {
				rsJson = monitoringService.updateRule(params);
				redirectAttributes.addAttribute("id", (String)params.get("id"));
				redirectAttributes.addAttribute("edit_YN", "Y");
				
				returnUrl = "redirect:/rule";
				
			} catch(Exception e){
				e.printStackTrace();
				
			}
			
		} else {
			returnUrl = "redirect:/";
			
		}
		
		return returnUrl;
	
	}
	
	@GetMapping(value = "/delRule")
	public String delrule(HttpServletRequest request, Locale locale, Model model, RedirectAttributes redirectAttributes) throws Exception {
		Enumeration enumber = request.getParameterNames(); 
		HashMap params = new HashMap(); 
		JSONObject rsJson = new JSONObject();
		Object loginYn = request.getSession().getAttribute("loginYN");
		String returnUrl = "";
		String user_key = (String)request.getSession().getAttribute("user_key");
		
		
		while (enumber.hasMoreElements()){ 
			String key = enumber.nextElement().toString(); 
			String value = request.getParameter(key);
				
			params.put(key, value);
				
		}
		
		params.put("user_key", user_key);
		
		if(loginYn != null && loginYn == "Y") {
			try {
				rsJson = monitoringService.deleteRule(params);
				redirectAttributes.addAttribute("del_YN", "Y");
				
				returnUrl = "redirect:/rule";
				
			} catch(Exception e){
				e.printStackTrace();
				
			}
			
		} else {
			returnUrl = "redirect:/";
			
		}
		
		return returnUrl;
	
	}
	
	@GetMapping(value = "/delNotification")
	public String delNotification(HttpServletRequest request, Locale locale, Model model, RedirectAttributes redirectAttributes) throws Exception {
		Enumeration enumber = request.getParameterNames(); 
		HashMap params = new HashMap(); 
		JSONObject rsJson = new JSONObject();
		Object loginYn = request.getSession().getAttribute("loginYN");
		String returnUrl = "";
		String user_key = (String)request.getSession().getAttribute("user_key");
		
		
		while (enumber.hasMoreElements()){ 
			String key = enumber.nextElement().toString(); 
			String value = request.getParameter(key);
				
			params.put(key, value);
				
		}
		
		params.put("user_key", user_key);
		
		if(loginYn != null && loginYn == "Y") {
			try {
				rsJson = monitoringService.deleteNotification(params);
				redirectAttributes.addAttribute("del_YN", "Y");
				
				returnUrl = "redirect:/notification";
				
			} catch(Exception e){
				e.printStackTrace();
				
			}
			
		} else {
			returnUrl = "redirect:/";
			
		}
		
		return returnUrl;
	
	}
	
	@GetMapping(value = "/newRule")
	public String newrule(HttpServletRequest request, Locale locale, Model model) throws Exception {
		Object loginYn = request.getSession().getAttribute("loginYN");
		String returnUrl = "";
		
		if(loginYn != null && loginYn == "Y") {
			try {
				returnUrl = "/newRule";
				
			} catch(Exception e){
				e.printStackTrace();
				
			}
			
		} else {
			returnUrl = "redirect:/";
			
		}
		
		return returnUrl;
	
	}
	
	@PostMapping(value = "/newRuleProc.do")
	public String newruleProc(HttpServletRequest request, Locale locale, Model model, RedirectAttributes redirectAttributes) {
		Enumeration enumber = request.getParameterNames(); 
		HashMap params = new HashMap(); 
		JSONObject rsJson = new JSONObject();
		Object loginYn = request.getSession().getAttribute("loginYN");
		String returnUrl = "";
		String user_key = (String)request.getSession().getAttribute("user_key");
		
		
		while (enumber.hasMoreElements()){ 
			String key = enumber.nextElement().toString(); 
			String value = request.getParameter(key);
				
			params.put(key, value);
				
		}
		
		params.put("user_key", user_key);
		
		if(loginYn != null && loginYn == "Y") {
			try {
				rsJson = monitoringService.newRule(params);
				redirectAttributes.addAttribute("new_YN", "Y");
				
				returnUrl = "redirect:/rule";
				
			} catch(Exception e){
				e.printStackTrace();
				
			}
			
		} else {
			returnUrl = "redirect:/";
			
		}
		
		return returnUrl;
	
	}
	
}
