import React from "react";
import { useParams } from "react-router-dom";

function User() {
  const { id } = useParams();
  return (
    <div>
      <h2> Hello i am a user</h2>
      <h4>User ID: {id}</h4>
    </div>
  );
}

export default User;
