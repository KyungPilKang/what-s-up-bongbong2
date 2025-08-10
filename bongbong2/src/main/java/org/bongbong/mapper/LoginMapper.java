package org.bongbong.mapper;

import java.util.HashMap;

import org.springframework.stereotype.Repository;

@Repository
public interface LoginMapper {
	
	public HashMap loginProc(HashMap params);
	
	public HashMap selectUser(HashMap params);

}
