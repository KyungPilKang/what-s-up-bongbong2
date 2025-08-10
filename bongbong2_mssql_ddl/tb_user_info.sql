USE [bongbong]
GO

/****** Object:  Table [dbo].[user_info]    Script Date: 2025-08-10 ¿ÀÀü 9:16:36 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE TABLE [dbo].[user_info](
	[user_key] [char](8) NOT NULL,
	[user_id] [varchar](10) NOT NULL,
	[user_pw] [varbinary](256) NOT NULL,
	[user_nm] [varchar](10) NOT NULL,
	[slack_url] [varchar](100) NOT NULL
) ON [PRIMARY]
GO


