import React from "react";
import { Link } from "react-router-dom";
import { NavLink } from "react-router-dom";
function Home() {
  return (
      <div className="container mt-5">
      {/*<Link to="/about">About</Link>
      <NavLink
        to="/users"
        style={({ isActive }) => ({
          fontWeight: isActive ? "bold" : "normal",
          color: isActive ? "blue" : "black",
        })}
      >
        Users
      </NavLink>
      */}
        <h2 h2 > I am home page </h2 >
    </div>
  );
}

export default Home;
