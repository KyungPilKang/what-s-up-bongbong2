USE [bongbong]
GO

/****** Object:  Table [dbo].[notifications]    Script Date: 2025-08-10 ¿ÀÀü 9:16:32 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE TABLE [dbo].[notifications](
	[id] [int] NULL,
	[date] [datetime] NULL,
	[reason] [nvarchar](255) NULL,
	[image] [nvarchar](500) NULL,
	[user_key] [nvarchar](255) NULL
) ON [PRIMARY]
GO


