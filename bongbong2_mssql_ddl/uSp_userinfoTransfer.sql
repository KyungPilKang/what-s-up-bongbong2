USE [bongbong]
GO

/****** Object:  StoredProcedure [dbo].[uSp_userInfoTransfer]    Script Date: 2025-08-10 ¿ÀÀü 10:14:28 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO


CREATE PROCEDURE [dbo].[uSp_userInfoTransfer]
		@i_type				VARCHAR(10),
		@i_user_id			VARCHAR(10),
		@i_user_pw			VARCHAR(100)	= '',
		@i_slack_url		VARCHAR(100)	= ''
		
AS
DECLARE @v_result_code		CHAR(4)		    = '9999'
DECLARE @v_user_key			CHAR(8)			= ''
DECLARE @v_user_nm			VARCHAR(10)		= ''
DECLARE @v_user_id			VARCHAR(10)		= ''
DECLARE @v_slack_url		VARCHAR(100)	= ''

BEGIN
	IF(@i_type = 'SELECT')
	BEGIN
		IF EXISTS(SELECT TOP 1 user_key
					FROM bongbong.dbo.user_info WITH(READUNCOMMITTED)
				   WHERE user_id = @i_user_id)
		BEGIN
			SELECT TOP 1  @v_user_key = user_key, @v_user_nm = user_nm, @v_user_id = user_id, @v_slack_url = slack_url
			  FROM bongbong.dbo.user_info WITH(READUNCOMMITTED)
			 WHERE user_id = @i_user_id

			SET @v_result_code = '0000'

		END
		ELSE

		BEGIN
			SET @v_result_code = '9999'

		END

		SELECT @v_result_code AS 'result_code', @v_user_key AS 'user_key', @v_user_nm AS 'user_nm', @v_user_id AS 'user_id', @v_slack_url AS 'slack_url'

		RETURN

	END
	ELSE IF(@i_type = 'UPDATE')
	BEGIN
		IF(@i_user_pw = '')
		BEGIN
			UPDATE bongbong.dbo.user_info
			   SET slack_url = @i_slack_url
			 WHERE user_id = @i_user_id

		END
		ELSE IF(@i_slack_url = '')
		BEGIN
			UPDATE bongbong.dbo.user_info
			   SET user_pw = HASHBYTES('SHA2_256', @i_user_pw)
			 WHERE user_id = @i_user_id

		END
		ELSE
		BEGIN
			UPDATE bongbong.dbo.user_info
			   SET user_pw = HASHBYTES('SHA2_256', @i_user_pw),
				   slack_url = @i_slack_url
			 WHERE user_id = @i_user_id

		END

		SET @v_result_code = '0000'

		SELECT @v_result_code AS 'result_code', @v_user_key AS 'user_key', @v_user_nm AS 'user_nm', @v_user_id AS 'user_id', @v_slack_url AS 'slack_url'

		RETURN

	END
	
END
GO


