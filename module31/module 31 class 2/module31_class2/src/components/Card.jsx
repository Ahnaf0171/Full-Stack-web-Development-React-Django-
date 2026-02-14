import React from "react";

const card = ({ children }) => {
    /* children ta hocche akta component */
  return (
    <div style={{ border: "5px solid gray", margin: "10px", padding: "10px" }}>
      {children}
    </div>
  );
};

export default card;
