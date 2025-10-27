CREATE PROCEDURE db.sample
As
BEGIN
    SELECT
        account_number,
        balance,
        customer_name,
        address
    FROM accounts
END