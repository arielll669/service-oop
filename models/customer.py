class Customer:
    """
    Data model for a Customer
    """

    def __init__(self, full_name, email, customer_type, discount, total_sale, customer_id=None):
        self.id = customer_id
        self.full_name = full_name
        self.email = email
        self.type = customer_type
        self.discount = discount
        self.total_sale = total_sale

    def to_dict(self):
        """
        Converts the Customer object to a dictionary for MongoDB
        """
        customer_dict = {
            "fullName": self.full_name,
            "email": self.email,
            "type": self.type,
            "discount": self.discount,
            "totalSale": self.total_sale
        }

        if self.id:
            customer_dict["id"] = self.id

        return customer_dict

    @staticmethod
    def from_dict(data):
        """
        Creates a Customer object from a MongoDB dictionary
        """
        return Customer(
            full_name=data.get("fullName"),
            email=data.get("email"),
            customer_type=data.get("type"),
            discount=data.get("discount"),
            total_sale=data.get("totalSale"),
            customer_id=data.get("id")
        )

    @staticmethod
    def serialize(customer_doc):
        """
        Serializes a MongoDB document to JSON format
        Removes MongoDB _id field
        """
        if customer_doc and "_id" in customer_doc:
            del customer_doc["_id"]
        return customer_doc
