import React, { useState } from "react";
import "bootstrap/dist/css/bootstrap.min.css";
import FeedbackCard from "./components/FeedbackCard";


function App() {
  const [feedbacks, setFeedbacks] = useState([]);
  const [formData, setFormData] = useState({
    name: "",
    feedback: "",
  });
  const handleChange = (event) => {
    const { name, value } = event.target;
    console.log(name, value);
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleForm = (event) => {
    event.preventDefault();
    console.log(formData);

    setFeedbacks((prev) => [...prev, formData]);
    setFormData({
      name: "",
      feedback: "",
    });
  };
  const handleClearAll = () => {
    setFeedbacks([]);
  }

  return (
    <div className="container">
      <h2 className="text-center">Feed Back Form</h2>
      <form className="mb-4" onSubmit={handleForm}>
        <div className="mb-3">
          <input
            type="text"
            name="name"
            className="form-control"
            value={formData.name}
            placeholder="Enter your Name:"
            onChange={handleChange}
          />
        </div>

        <div className="mb-3">
          <textarea
            name="feedback"
            className="form-control"
            value={formData.feedback}
            placeholder="Enter your Feedback:"
            onChange={handleChange}
          ></textarea>
        </div>

        <button type="submit" className="btn btn-primary me-2">
          Submit
        </button>
        <button type="button" className="btn btn-danger" onClick={handleClearAll}>
          Clear All
        </button>
      </form>
      <div className="row">
        {feedbacks.map((fb, index) => (
        <div className="col-md-6" key={index}>
          <FeedbackCard name={fb.name} feedback={fb.feedback} />
        </div>
        ))}
      </div>
    </div>
  );
}

export default App;
