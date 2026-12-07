CREATE DATABASE OrderDB;
GO

USE OrderDB;
GO

CREATE TABLE Products (
    ProductID INT PRIMARY KEY,
    ProductName VARCHAR(100),
    Price DECIMAL(10,2),
    Stock INT NOT NULL CHECK (Stock >= 0)
);

CREATE TABLE Orders (
    OrderID INT PRIMARY KEY IDENTITY(1,1),
    CustomerName VARCHAR(100) NOT NULL,
    ProductID INT NOT NULL,
    Quantity INT NOT NULL CHECK (Quantity > 0),
    Status VARCHAR(30) DEFAULT 'Pending',
    OrderDate DATETIME DEFAULT GETDATE(),

    FOREIGN KEY (ProductID)
        REFERENCES Products(ProductID)
);

INSERT INTO Products
VALUES
(101, 'Laptop', 50000, 50),
(102, 'Mouse', 500, 100),
(103, 'Keyboard', 1500, 75);

SELECT * FROM Products;


CREATE OR ALTER PROCEDURE usp_PlaceOrder
    @CustomerName VARCHAR(100),
    @ProductID INT,
    @Quantity INT
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    BEGIN TRY

        BEGIN TRANSACTION;

        DECLARE @AvailableStock INT;

        -- Validate quantity
        IF @Quantity IS NULL OR @Quantity <= 0
        BEGIN
            THROW 50001, 'Invalid quantity', 1;
        END;

        -- Check available stock
        SELECT @AvailableStock = Stock
        FROM Products WITH (UPDLOCK, HOLDLOCK)
        WHERE ProductID = @ProductID;

        -- Check whether product exists
        IF @AvailableStock IS NULL
        BEGIN
            THROW 50002, 'Product not found', 1;
        END;

        -- Check sufficient stock
        IF @AvailableStock < @Quantity
        BEGIN
            THROW 50003, 'Insufficient stock', 1;
        END;

        -- Insert order
        INSERT INTO Orders
        (CustomerName, ProductID, Quantity)
        VALUES
        (@CustomerName, @ProductID, @Quantity);

        -- Reduce stock
        UPDATE Products
        SET Stock = Stock - @Quantity
        WHERE ProductID = @ProductID;

        COMMIT TRANSACTION;

    END TRY

    BEGIN CATCH

        IF @@TRANCOUNT > 0
        BEGIN
            ROLLBACK TRANSACTION;
        END;

        THROW;

    END CATCH;
END;
GO


CREATE OR ALTER VIEW vw_order_summary
AS
SELECT
    o.OrderID,
    o.CustomerName,
    p.ProductName,
    o.Quantity,
    p.Price,
    o.Quantity * p.Price AS TotalAmount,
    o.Status,
    o.OrderDate
FROM Orders o
INNER JOIN Products p
ON o.ProductID = p.ProductID;
GO

USE OrderDB;

UPDATE Products
SET Stock = 15
WHERE ProductID = 101;

SELECT * FROM Products;