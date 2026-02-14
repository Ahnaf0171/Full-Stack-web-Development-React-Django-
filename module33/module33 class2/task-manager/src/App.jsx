import React, { useEffect } from "react";
import App_header from "./components/App_header.jsx";
import { useState } from "react";
import TaskForm from "./components/TaskForm.jsx";
import TaskFilter from "./components/TaskFilter.jsx";
import TaskList from "./components/Tasklist.jsx";
function App() {
  const [tasks, setTasks] = useState([]);
  const [filter, setFilter] = useState("all");

  const handleTask = (newTask) => {
    const updatedTasks = [...tasks, newTask];
    setTasks(updatedTasks);

    localStorage.setItem("tasks", JSON.stringify(updatedTasks));
  };

  const TaskCounts = {
    all: tasks.length,
    completed: tasks.filter((task) => task.completed).length,
    pending: tasks.filter((task) => !task.completed).length,
  };

  const filteredTasks = tasks.filter((task) => {
    if (filter === "completed") return task.completed;
    if (filter === "pending") return !task.completed;
    return true; // for "all" filter
  });

  const handleDelete = (id) => {
    const updatedTasks = tasks.filter((task) => task.id !== id);
    setTasks(updatedTasks);
    localStorage.setItem("tasks", JSON.stringify(updatedTasks));
  };

  const handleToggleComplete = (id) => {
    const updatedTasks = tasks.map((task) =>
      task.id === id ? { ...task, completed: !task.completed } : task,
    );
    setTasks(updatedTasks);
    localStorage.setItem("tasks", JSON.stringify(updatedTasks));
  };

  useEffect(() => {
    const storedTask = JSON.parse(localStorage.getItem("tasks")) || [];
    setTasks(storedTask);
    console.log(storedTask);
  }, []);

  return (
    <div className="min-h-screen bg-gray-100 py-8 px-4">
      <div className="max-w-3xl mx-auto">
        {/* max-w-3xl → divটা কতটা চওড়া হতে পারবে সেটার limit
        mx-auto → ওই limited width divটাকে মাঝখানে বসানো */}
        <App_header />
        <TaskForm handleTask={handleTask} />
        <TaskFilter
          currentFilter={filter}
          onFilterChange={setFilter}
          TaskCounts={TaskCounts}
        />
        <TaskList
          tasks={filteredTasks}
          handleDelete={handleToggleComplete}
          handleToggleComplete={handleToggleComplete}
        />
      </div>
    </div>
  );
}

export default App;
