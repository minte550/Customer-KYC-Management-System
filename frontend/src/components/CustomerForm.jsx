
import { useState } from "react";

function CustomerForm() {
  const [message, setMessage] = useState("");
  const [customer, setCustomer] = useState(null);
  const [loading, setLoading] = useState(false);

  async function handleSubmit(event) {
    event.preventDefault();
    setLoading(true);
    setMessage("");
    setCustomer(null);

    const form = event.currentTarget;
    const formData = new FormData(form);

    const customerData = {
      first_name: formData.get("first_name"),
      middle_name: formData.get("middle_name"),
      last_name: formData.get("last_name"),
      sex: formData.get("sex"),
      date_of_birth: formData.get("date_of_birth"),
      region: formData.get("region"),
      zone: formData.get("zone"),
      woreda: formData.get("woreda"),
      daily_sales: Number(formData.get("daily_sales")),
      number_of_employees: Number(formData.get("number_of_employees")),
    };

    try {
      const response = await fetch("http://localhost:8000/customers", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(customerData),
      });

      const result = await response.json();

      if (!response.ok) {
        setMessage("Registration failed. Please check your information.");
        console.log(result);
        return;
      }

      setMessage("Customer registered successfully!");
      setCustomer(result.customer);
      form.reset();
    } catch (error) {
      setMessage("Could not connect to the backend.");
      console.error(error);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div>
      <h2>Register New Customer</h2>

      <form onSubmit={handleSubmit}>
        <label>First Name</label>
        <input name="first_name" type="text" required />

        <label>Middle Name</label>
        <input name="middle_name" type="text" required />

        <label>Last Name</label>
        <input name="last_name" type="text" required />

        <label>Sex</label>
        <select name="sex" required>
          <option value="">Select sex</option>
          <option value="Male">Male</option>
          <option value="Female">Female</option>
        </select>

        <label>Date of Birth</label>
        <input name="date_of_birth" type="date" required />

        <label>Region</label>
        <input name="region" type="text" required />

        <label>Zone</label>
        <input name="zone" type="text" required />

        <label>Woreda</label>
        <input name="woreda" type="text" required />

        <label>Daily Sales</label>
        <input name="daily_sales" type="number" min="0.01" step="any" required />

        <label>Number of Employees</label>
        <input name="number_of_employees" type="number" min="0" step="1" required />

        <button type="submit" disabled={loading}>
          {loading ? "Registering..." : "Register Customer"}
        </button>
      </form>

      <p>{message}</p>

      {customer && (
        <div>
          <h3>Registered Customer</h3>
          <p>ID: {customer.id}</p>
          <p>First Name: {customer.first_name}</p>
          <p>Last Name: {customer.last_name}</p>
        </div>
      )}
    </div>
  );
}

export default CustomerForm;
