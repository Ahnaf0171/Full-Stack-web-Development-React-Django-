import React from "react";
import "bootstrap/dist/css/bootstrap.min.css";
import ContactForm from "./components/ContactForm.jsx";
import Users from "./components/Users.jsx";
import Posts from "./components/Posts.jsx";
import { BrowserRouter, Route, Routes } from "react-router-dom";
import Home from "./pages/Home.jsx";
import About from "./pages/About.jsx";
import Navbar from "./components/Navbar.jsx";
import User from "./components/User.jsx";

function App() {
  return (
    <div>
      {/* <ContactForm />
      <Users />
      <Posts /> */}
      <BrowserRouter>
        <Navbar />
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/about" element={<About />} />
          <Route path="/users" element={<Users />} />
          <Route path="/user/:id" element={<User />} />
          <Route path="/posts" element={<Posts />} />
          <Route path="/contact" element={<ContactForm />} />
        </Routes>
      </BrowserRouter>
    </div>
  );
}

export default App;
