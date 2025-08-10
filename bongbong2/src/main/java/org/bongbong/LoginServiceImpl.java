package org.bongbong;

import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.net.HttpURLConnection;
import java.net.MalformedURLException;
import java.net.URL;
import java.util.HashMap;

import org.bongbong.mapper.LoginMapper;
import org.json.JSONArray;
import org.json.JSONException;
import org.json.JSONObject;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

@Service
public class LoginServiceImpl implements LoginService{
	
	@Autowired
	LoginMapper loginMapper;

	@Override
	public HashMap submitUser(HashMap params) throws Exception{
		HashMap resultMap = new HashMap<String, String>();
		HashMap returnMap = new HashMap<String, String>();
		
		params.put("result_code", "");
		
		resultMap = loginMapper.loginProc(params);
		
		if("0000".equals((String)resultMap.get("result_code"))) {
			returnMap.put("code", "0000");
			returnMap.put("user_key", (String)resultMap.get("user_key"));
			returnMap.put("user_nm", (String)resultMap.get("user_nm"));
			returnMap.put("user_id", (String)resultMap.get("user_id"));
			
		} else {
			returnMap.put("code", params.get("result_code"));
			
		}
		
		return returnMap;
	}

	@Override
	public HashMap selectUser(HashMap params) throws Exception {
		HashMap resultMap = new HashMap<String, String>();
		HashMap returnMap = new HashMap<String, String>();
		
		params.put("result_code", "");
		params.put("i_type", "SELECT");
		params.put("i_slack_url", "");
		
		resultMap = loginMapper.selectUser(params);
		
		return resultMap;
	}
	
	@Override
	public HashMap updateUser(HashMap params) throws Exception {
		HashMap resultMap = new HashMap<String, String>();
		HashMap returnMap = new HashMap<String, String>();
		
		params.put("result_code", "");
		params.put("i_type", "UPDATE");
		
		resultMap = loginMapper.selectUser(params);
		
		return resultMap;
	}

}
