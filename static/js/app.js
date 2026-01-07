const { useState, useEffect } = React;

// API URL - Relative path (works in both localhost and production)
const API_URL = '/customers';

// Customer Table Component
function CustomersTable({ customers, loading, error }) {
    if (loading) {
        return (
            <div className="text-center my-5">
                <div className="spinner-border text-primary" role="status">
                    <span className="visually-hidden">Loading...</span>
                </div>
                <p className="mt-3">Loading customers...</p>
            </div>
        );
    }

    if (error) {
        return (
            <div className="alert alert-danger" role="alert">
                <h4 className="alert-heading">Error!</h4>
                <p>{error}</p>
                <hr />
                <p className="mb-0">Make sure the Customers service is running.</p>
            </div>
        );
    }

    if (customers.length === 0) {
        return (
            <div className="alert alert-info" role="alert">
                No customers found.
            </div>
        );
    }

    return (
        <div className="table-responsive">
            <table className="table table-striped table-hover table-bordered">
                <thead className="table-dark">
                    <tr>
                        <th>ID</th>
                        <th>Full Name</th>
                        <th>Email</th>
                        <th>Type</th>
                        <th>Discount (%)</th>
                        <th>Total Sale ($)</th>
                    </tr>
                </thead>
                <tbody>
                    {customers.map((customer) => (
                        <tr key={customer.id}>
                            <td>{customer.id}</td>
                            <td>{customer.fullName}</td>
                            <td>{customer.email}</td>
                            <td>
                                <span className={`badge ${getTypeBadgeClass(customer.type)}`}>
                                    {customer.type}
                                </span>
                            </td>
                            <td>{customer.discount}%</td>
                            <td>${customer.totalSale}</td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
}

// Helper function for badge colors
function getTypeBadgeClass(type) {
    switch (type.toLowerCase()) {
        case 'vip':
            return 'bg-warning text-dark';
        case 'frequent':
        case 'frquent':
            return 'bg-success';
        case 'regular':
            return 'bg-primary';
        default:
            return 'bg-secondary';
    }
}

// Main App Component
function App() {
    const [customers, setCustomers] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    // Fetch customers from API
    useEffect(() => {
        fetchCustomers();
    }, []);

    const fetchCustomers = async () => {
        setLoading(true);
        setError(null);

        try {
            const response = await fetch(API_URL);

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();

            if (data.success) {
                setCustomers(data.data);
            } else {
                throw new Error(data.error || 'Failed to fetch customers');
            }
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="container my-5">
            <div className="card shadow">
                <div className="card-header bg-primary text-white">
                    <h1 className="h3 mb-0">
                        <i className="bi bi-people-fill"></i> Customers Management System
                    </h1>
                </div>
                <div className="card-body">
                    <div className="d-flex justify-content-between align-items-center mb-3">
                        <p className="text-muted mb-0">
                            Total customers: <strong>{customers.length}</strong>
                        </p>
                        <button
                            className="btn btn-sm btn-outline-primary"
                            onClick={fetchCustomers}
                            disabled={loading}
                        >
                            <i className="bi bi-arrow-clockwise"></i> Refresh
                        </button>
                    </div>

                    <CustomersTable
                        customers={customers}
                        loading={loading}
                        error={error}
                    />
                </div>
                <div className="card-footer text-muted text-center">
                    <small>Connected to API: {API_URL}</small>
                </div>
            </div>
        </div>
    );
}

// Render the app
const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(<App />);
