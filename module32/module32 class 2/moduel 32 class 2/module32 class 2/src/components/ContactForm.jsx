import React, { useState } from "react";

function ContactForm() {
  const [form, setForm] = useState({ name: "", email: "", message: "" });
  const handelChange = (e) => {
    const { name, value } = e.target;
    setForm((prv) => ({ ...prv, [name]: value }));
  };
  const handleSubmit = (e) => {
    e.preventDefault();
    alert("Thank you for contacting us");
    console.log(form);
    setForm({ name: "", email: "", message: "" });
  };

  return (
    <div className="container mt-5">
      <h2 className="mb-4">Contact Form</h2>
      <form onSubmit={handleSubmit}>
        <div className="mb-3">
          <label htmlFor="name" className="form-label">
            Name:
          </label>
          <input
            type="text"
            name="name"
            className="form-control"
            value={form.name}
            placeholder="Enter your Name"
            id="name"
            onChange={handelChange}
            required
          ></input>
        </div>
        <div className="mb-3">
          <label htmlFor="email" className="form-label">
            Email:
          </label>
          <input
            type="email"
            name="email"
            className="form-control"
            value={form.email}
            placeholder="Enter your Email: "
            id="email"
            onChange={handelChange}
            required
          ></input>
        </div>
        <div className="mb-3">
          <label htmlFor="message" className="form-label">
            Message:
          </label>
          <textarea
            name="message"
            className="form-control"
            value={form.message}
            placeholder="Write your Message:"
            id="message"
            rows={5}
            onChange={handelChange}
            required
          ></textarea>
        </div>
        <button type="submit" className="btn btn-primary">
          Submit
        </button>
      </form>
    </div>
  );
}

export default ContactForm;
