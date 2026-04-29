-- ExpenseTransactions table for MSSQL
-- Run this script manually if you prefer not to use the auto-init feature.

IF NOT EXISTS (
    SELECT * FROM INFORMATION_SCHEMA.TABLES
    WHERE TABLE_NAME = 'ExpenseTransactions'
)
BEGIN
    CREATE TABLE ExpenseTransactions (
        TransactionNo    INT IDENTITY(1,1) PRIMARY KEY,
        TransactionDate  DATE         NOT NULL DEFAULT GETDATE(),
        ExpenseType      VARCHAR(50)  NOT NULL,
        SpendAt          VARCHAR(50)  NOT NULL,
        Amount           DECIMAL(10,2) NOT NULL
    );
END
GO
