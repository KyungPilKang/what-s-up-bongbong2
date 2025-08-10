USE [bongbong]
GO

/****** Object:  Table [dbo].[devices]    Script Date: 2025-08-10 ¿ÀÀü 9:16:28 ******/
SET ANSI_NULLS ON
GO

SET QUOTED_IDENTIFIER ON
GO

CREATE TABLE [dbo].[devices](
	[id] [int] NULL,
	[name] [nvarchar](255) NULL,
	[url] [nvarchar](500) NULL,
	[status] [nvarchar](50) NULL,
	[roi_left] [int] NULL,
	[roi_top] [int] NULL,
	[roi_right] [int] NULL,
	[roi_bottom] [int] NULL,
	[user_key] [nvarchar](255) NULL
) ON [PRIMARY]
GO


