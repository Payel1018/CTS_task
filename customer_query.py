from database.customer_db import CUSTOMER_DB


def query_customer_db(customer_id: str) -> dict:

    """
    Retrieves customer information from mock database.
    """

    customer = CUSTOMER_DB.get(customer_id)

    if customer is None:
        raise ValueError(
            f"Customer {customer_id} not found"
        )

    return customer


# Test the function
if __name__ == "__main__":

    customer = query_customer_db("C101")

    print(customer)