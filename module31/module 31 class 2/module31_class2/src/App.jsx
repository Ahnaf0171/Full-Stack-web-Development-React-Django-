import React, { useState } from "react";
import Child from "./components/Child";
import Card from "./components/card";

const App = () => {
  const handleClick = (name) => {
    alert(`Hello i am ${name}`);
  };
  const [count, setCount] = useState(0);

  const handleIncrement = () => {
    setCount(count + 1);
  };
  const addten = (num) => {
    setCount(count + num)
  }

  const [inputvalue, setInputValue] = useState("");
  const form_submit = (event) => {
    event.preventDefault();
    alert(`Your name is: ${inputvalue} and your age is ${age}`);
  }
  const handlechange = (event) => {
    setInputValue(event.target.value)
  }
  const [age, setAge] = useState(0);
  const handleAge = (event) => {
    setAge(event.target.value)
  }
  return (
    <div>
      <Child name={"Ahnaf"} age={24} />
      <Child name={"fahim"} age={20} />
      <p>----------------------------</p>
      <Card>
        <Child name={"Rafi"} age={22} />
      </Card>
      <Card>
        <Child name={"Rafi"} age={22} />
      </Card>
      <button onClick={() => handleClick("Ahnaf")}>click me</button>
      <h1>{count}</h1>
      <button onClick={handleIncrement}>increment</button>
      <button onClick={() => { addten(10) }}> add_10</button>
      <form onSubmit={form_submit}>
        <input type="text" placeholder="Enter your name: " onChange={handlechange} ></input>
        <input type = "text" placeholder ="Enter your age:" onChange = {handleAge}></input>
        <button type="submit">Submit</button>
      </form>
    </div>
  );
};

export default App;
