from config.database import get_customers_collection

# Get customers collection
customers_collection = get_customers_collection()


def get_all():
    """
    Get complete list of customers
    """
    try:
        customers = list(customers_collection.find())
        # Remove MongoDB _id field
        for customer in customers:
            if "_id" in customer:
                del customer["_id"]
        return {"success": True, "data": customers}, 200
    except Exception as e:
        return {"success": False, "error": str(e)}, 500


def get_by_id(customer_id):
    """
    Get a specific customer by ID
    """
    try:
        # Convert id to integer
        try:
            customer_id = int(customer_id)
        except ValueError:
            return {"success": False, "error": "Invalid ID format"}, 400

        customer = customers_collection.find_one({"id": customer_id})

        if customer:
            if "_id" in customer:
                del customer["_id"]
            return {"success": True, "data": customer}, 200
        else:
            return {"success": False, "error": "Customer not found"}, 404
    except Exception as e:
        return {"success": False, "error": str(e)}, 500
