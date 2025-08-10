USE [bongbong]
GO

/****** Object:  StoredProcedure [dbo].[uSp_loginProc]    Script Date: 2025-08-10 ¿ÀÀü 9:15:27 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO


CREATE PROCEDURE [dbo].[uSp_loginProc]
		@i_user_id			VARCHAR(10),
		@i_user_pw			VARCHAR(100)
		
AS
DECLARE @v_user_pw			VARBINARY(256)	
DECLARE @v_result_code		CHAR(4)		    = '9999'
DECLARE @v_user_key			CHAR(8)
DECLARE @v_user_nm			VARCHAR(10)
DECLARE @v_user_id			VARCHAR(10)
DECLARE @v_slack_url		VARCHAR(100)

BEGIN
	IF EXISTS(SELECT TOP 1 user_key
				FROM bongbong.dbo.user_info WITH(READUNCOMMITTED)
			   WHERE user_id = @i_user_id)
	BEGIN
		SELECT TOP 1 @v_user_pw = user_pw, @v_user_key = user_key, @v_user_nm = user_nm, @v_user_id = user_id, @v_slack_url = slack_url
		  FROM bongbong.dbo.user_info WITH(READUNCOMMITTED)
	     WHERE user_id = @i_user_id

		IF(@v_user_pw = HASHBYTES('SHA2_256', @i_user_pw))
		BEGIN
			SET @v_result_code = '0000'

		END
		ELSE
		BEGIN
			SET @v_result_code = '9999'

		END

	END
	ELSE

	BEGIN
		SET @v_result_code = '9998'

	END

	SELECT @v_result_code AS 'result_code', @v_user_key AS 'user_key', @v_user_nm AS 'user_nm', @v_user_id AS 'user_id', @v_slack_url AS 'slack_url'

	RETURN
	
END
GO


