package org.bongbong;

import java.util.HashMap;

import org.json.JSONArray;
import org.json.JSONObject;

public interface MonitoringService {
	
	public JSONArray deviceInfo(String user_key) throws Exception;
	
	public JSONArray notification(String user_key) throws Exception;
	
	public JSONObject editDevice(HashMap params) throws Exception;
	
	public JSONObject updateDevice(HashMap params) throws Exception;
	
	public JSONObject deleteDevice(HashMap params) throws Exception;
	
	public JSONObject newDevice(HashMap params) throws Exception;
	
	public JSONArray ruleInfo(String user_key) throws Exception;
	
	public JSONObject editRule(HashMap params) throws Exception;
	
	public JSONObject updateRule(HashMap params) throws Exception;
	
	public JSONObject deleteRule(HashMap params) throws Exception;
	
	public JSONObject deleteNotification(HashMap params) throws Exception;
	
	public JSONObject newRule(HashMap params) throws Exception;
}
