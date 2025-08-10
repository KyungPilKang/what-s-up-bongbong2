package org.bongbong;

import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.net.HttpURLConnection;
import java.net.MalformedURLException;
import java.net.URL;
import java.util.ArrayList;
import java.util.HashMap;

import org.bongbong.mapper.LoginMapper;
import org.json.JSONArray;
import org.json.JSONException;
import org.json.JSONObject;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

@Service
public class MonitoringServiceImpl implements MonitoringService{

	@Override
	public JSONArray deviceInfo(String user_key) throws Exception {
		JSONArray jsonArray = new JSONArray();
		JSONObject params = new JSONObject();
		
		params.put("user_key", user_key);
		
		jsonArray = RestApiUtil.callApiPostRqJsonRsJsonArr(params, "http://34.22.78.217:28081/devices");
		
		return jsonArray;
		
	}
	
	@Override
	public JSONArray notification(String user_key) throws Exception {
		JSONArray jsonArray = new JSONArray();
		JSONObject params = new JSONObject();
		
		params.put("user_key", user_key);
		
		jsonArray = RestApiUtil.callApiPostRqJsonRsJsonArr(params, "http://34.22.78.217:28081/notifications");
		
		return jsonArray;
		
	}
	
	@Override
	public JSONObject editDevice(HashMap params) throws Exception {
		JSONObject rsJson = new JSONObject();
		JSONObject jsonParams = new JSONObject();
		
		jsonParams.put("user_key", (String)params.get("user_key"));
		
		rsJson = RestApiUtil.callApiPostRqJsonRsJson(jsonParams, "http://34.22.78.217:28081/devices/info/"+(String)params.get("id"));
		
		return rsJson;
		
	}
	
	@Override
	public JSONObject updateDevice(HashMap params) throws Exception {
		JSONObject rsJson = new JSONObject();
		JSONObject jsonParams = new JSONObject();
		JSONObject temmJson = new JSONObject();
		
		String left = (String)params.get("roi_left");
		String top = (String)params.get("roi_top");
		String right = (String)params.get("roi_right");
		String bottom = (String)params.get("roi_bottom");
		
		temmJson.put("left", Integer.valueOf(left.replace("%", "")));
		temmJson.put("top", Integer.valueOf(top.replace("%", "")));
		temmJson.put("right", Integer.valueOf(right.replace("%", "")));
		temmJson.put("bottom", Integer.valueOf(bottom.replace("%", "")));
		
		jsonParams.put("roi", temmJson);
		jsonParams.put("user_key", params.get("user_key"));
		jsonParams.put("name", params.get("name"));
		jsonParams.put("url", params.get("url"));
		
		rsJson = RestApiUtil.callApiPostRqJsonRsJson(jsonParams, "http://34.22.78.217:28081/devices/update/"+(String)params.get("id"));
		
		return rsJson;
		
	}
	
	@Override
	public JSONObject deleteDevice(HashMap params) throws Exception {
		JSONObject rsJson = new JSONObject();
		JSONObject jsonParams = new JSONObject();
		
		jsonParams.put("user_key", (String)params.get("user_key"));
		
		rsJson = RestApiUtil.callApiPostRqJsonRsJson(jsonParams, "http://34.22.78.217:28081/devices/remove/"+(String)params.get("id"));
		
		return rsJson;
		
	}
	
	@Override
	public JSONObject newDevice(HashMap params) throws Exception {
		JSONObject rsJson = new JSONObject();
		JSONObject jsonParams = new JSONObject();
		JSONObject temmJson = new JSONObject();
		
		String left = (String)params.get("roi_left");
		String top = (String)params.get("roi_top");
		String right = (String)params.get("roi_right");
		String bottom = (String)params.get("roi_bottom");
		
		temmJson.put("left", Integer.valueOf(left.replace("%", "")));
		temmJson.put("top", Integer.valueOf(top.replace("%", "")));
		temmJson.put("right", Integer.valueOf(right.replace("%", "")));
		temmJson.put("bottom", Integer.valueOf(bottom.replace("%", "")));
		
		jsonParams.put("roi", temmJson);
		jsonParams.put("user_key", params.get("user_key"));
		jsonParams.put("name", params.get("name"));
		jsonParams.put("url", params.get("url"));
		
		rsJson = RestApiUtil.callApiPostRqJsonRsJson(jsonParams, "http://34.22.78.217:28081/devices/create");
		
		return rsJson;
		
	}
	
	@Override
	public JSONArray ruleInfo(String user_key) throws Exception {
		JSONArray jsonArray = new JSONArray();
		JSONObject params = new JSONObject();
		
		params.put("user_key", user_key);
		
		jsonArray = RestApiUtil.callApiPostRqJsonRsJsonArr(params, "http://34.22.78.217:28081/alarms");
		
		return jsonArray;
		
	}
	
	@Override
	public JSONObject editRule(HashMap params) throws Exception {
		JSONObject rsJson = new JSONObject();
		JSONObject jsonParams = new JSONObject();
		
		jsonParams.put("user_key", (String)params.get("user_key"));
		
		rsJson = RestApiUtil.callApiPostRqJsonRsJson(jsonParams, "http://34.22.78.217:28081/alarms/info/"+(String)params.get("id"));
		
		return rsJson;
		
	}
	
	@Override
	public JSONObject updateRule(HashMap params) throws Exception {
		JSONObject rsJson = new JSONObject();
		JSONObject jsonParams = new JSONObject();
		String sensitivity = (String)params.get("sensitivity");
		
		jsonParams.put("user_key", params.get("user_key"));
		jsonParams.put("name", params.get("name"));
		jsonParams.put("description", params.get("description"));
		jsonParams.put("sensitivity", Integer.valueOf(sensitivity));
		
		rsJson = RestApiUtil.callApiPostRqJsonRsJson(jsonParams, "http://34.22.78.217:28081/alarms/update/"+(String)params.get("id"));
		
		return rsJson;
		
	}
	
	@Override
	public JSONObject deleteRule(HashMap params) throws Exception {
		JSONObject rsJson = new JSONObject();
		JSONObject jsonParams = new JSONObject();
		
		jsonParams.put("user_key", (String)params.get("user_key"));
		
		rsJson = RestApiUtil.callApiPostRqJsonRsJson(jsonParams, "http://34.22.78.217:28081/alarms/delete/"+(String)params.get("id"));
		
		return rsJson;
		
	}
	
	@Override
	public JSONObject deleteNotification(HashMap params) throws Exception {
		JSONObject rsJson = new JSONObject();
		JSONObject jsonParams = new JSONObject();
		
		jsonParams.put("user_key", (String)params.get("user_key"));
		
		rsJson = RestApiUtil.callApiPostRqJsonRsJson(jsonParams, "http://34.22.78.217:28081/notifications/delete/"+(String)params.get("id"));
		
		return rsJson;
		
	}
	
	@Override
	public JSONObject newRule(HashMap params) throws Exception {
		JSONObject rsJson = new JSONObject();
		JSONObject jsonParams = new JSONObject();
		JSONObject temmJson = new JSONObject();
		String sensitivity = (String)params.get("sensitivity");
		
		jsonParams.put("user_key", params.get("user_key"));
		jsonParams.put("name", params.get("name"));
		jsonParams.put("description", params.get("description"));
		jsonParams.put("sensitivity", Integer.valueOf(sensitivity));
		
		rsJson = RestApiUtil.callApiPostRqJsonRsJson(jsonParams, "http://34.22.78.217:28081/alarms/create");
		
		return rsJson;
		
	}
	
}
