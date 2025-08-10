USE [bongbong]
GO

/****** Object:  Table [dbo].[alarms]    Script Date: 2025-08-10 ¿ÀÀü 9:16:25 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE TABLE [dbo].[alarms](
	[id] [int] NULL,
	[name] [nvarchar](255) NULL,
	[sensitivity] [int] NULL,
	[description] [nvarchar](max) NULL,
	[user_key] [nvarchar](255) NULL
) ON [PRIMARY] TEXTIMAGE_ON [PRIMARY]
GO


