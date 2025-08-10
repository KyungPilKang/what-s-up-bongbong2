package org.bongbong;

import java.util.HashMap;

import org.json.JSONArray;

public interface LoginService {
	
	public HashMap submitUser(HashMap params) throws Exception;
	
	public HashMap selectUser(HashMap params) throws Exception;
	
	public HashMap updateUser(HashMap params) throws Exception;
	
}
