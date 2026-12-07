IF DB_ID('LearningDB') IS NULL CREATE DATABASE LearningDB;
GO
USE LearningDB;
GO
IF OBJECT_ID('dbo.Learners', 'U') IS NULL
CREATE TABLE dbo.Learners (LearnerID INT PRIMARY KEY, LearnerName VARCHAR(100) NOT NULL);
IF OBJECT_ID('dbo.Enrollments', 'U') IS NULL
CREATE TABLE dbo.Enrollments (LearnerID INT REFERENCES dbo.Learners(LearnerID), CourseName VARCHAR(100), Progress INT CHECK (Progress BETWEEN 0 AND 100), PRIMARY KEY(LearnerID, CourseName));
GO
DECLARE @i INT = 101;
WHILE @i <= 150
BEGIN
    IF NOT EXISTS (SELECT 1 FROM dbo.Learners WHERE LearnerID=@i)
        INSERT dbo.Learners VALUES (@i, CASE WHEN @i=101 THEN 'Arun' ELSE CONCAT('Learner ', @i) END);
    IF NOT EXISTS (SELECT 1 FROM dbo.Enrollments WHERE LearnerID=@i AND CourseName='Python')
        INSERT dbo.Enrollments VALUES (@i, 'Python', 75);
    SET @i += 1;
END;
GO
CREATE OR ALTER VIEW dbo.vw_LearnerProgress AS
SELECT l.LearnerID, l.LearnerName, e.CourseName, e.Progress
FROM dbo.Learners l JOIN dbo.Enrollments e ON l.LearnerID=e.LearnerID;
GO
SELECT * FROM dbo.vw_LearnerProgress;
