from sqlalchemy import text
from datapipeline.storage.database import engine


def get_monthly_revenue_rolling_window():
    """Requirement: Monthly revenue rolling window"""
    query = text(
        """
        SELECT 
            date_trunc('month', timestamp) as month,
            SUM(amount) OVER (
                ORDER BY date_trunc('month', timestamp)
                ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
            ) as rolling_revenue
        FROM transactions;
    """
    )
    with engine.connect() as conn:
        return conn.execute(query).fetchall()


def get_sales_moving_average():
    """Requirement: Moving average of sales"""
    query = text(
        """
        SELECT 
            timestamp,
            AVG(amount) OVER (
                ORDER BY timestamp 
                ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
            ) as moving_avg_sales
        FROM transactions;
    """
    )
    with engine.connect() as conn:
        return conn.execute(query).fetchall()


def get_top_customer_lifetime_value():
    """Requirement: Top customer lifetime value"""
    query = text(
        """
        SELECT 
            customer_id, 
            SUM(amount) as ltv
        FROM transactions
        GROUP BY customer_id
        ORDER BY ltv DESC
        LIMIT 10;
    """
    )
    with engine.connect() as conn:
        return conn.execute(query).fetchall()
