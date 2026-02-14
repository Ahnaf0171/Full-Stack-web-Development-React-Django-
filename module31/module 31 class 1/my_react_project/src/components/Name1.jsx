import React from "react";

// props destructuring kore nite pari
function Name1({ name, age, post }) {
  return (
    <div>
      <h1>
        My name is {name} and age {age} and I am a {post}
      </h1>
    </div>
  );
}

export default Name1;
