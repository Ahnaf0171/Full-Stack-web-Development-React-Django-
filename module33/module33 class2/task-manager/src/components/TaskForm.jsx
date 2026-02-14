import { PlusCircle } from "lucide-react";
import React from "react";
import { useState } from "react";

function TaskForm({ handleTask }) {
  const [title, setTitle] = useState("");
  const [category, setCategory] = useState("Study");
  const [priority, setPriority] = useState("medium");
  const [error, setError] = useState("");
  const handlechange = (e) => {
    e.preventDefault();
    if (title.trim() === "") {
      setError("Task title cannot be empty");
      return;
    }

    const newTask = {
      id: crypto.randomUUID(),
      title: title,
      category: category,
      priority: priority,
      completed: false,
      created_at: new Date().toISOString(),
    };
    handleTask(newTask);
    setTitle("");
    setCategory("Study");
    setPriority("medium");
    setError("");
  };

  return (
    <div className="bg-white p-6">
      <h2 className="text-xl font-semibold text-gray-800 mb-4">Add New Task</h2>
      <form onSubmit={handlechange} className="space-y-4">
        <div>
          <label htmlFor="task-title" className="block mb-1">
            Task title:
          </label>
          <input
            type="text"
            id="task-title"
            value={title}
            placeholder="Enter Task Title"
            onChange={(e) => setTitle(e.target.value)}
            className="border border-gray-300 rounded px-4 py-2 w-full"
          />
          {error && <p className="text-red-500 text-sm mt-1">{error}</p>}
        </div>
        <div>
          <label htmlFor="task-category" className="block mb-1">
            Category:
          </label>
          <select
            id="task-category"
            value={category}
            onChange={(e) => setCategory(e.target.value)}
            className="border border-gray-300 rounded px-4 py-2 w-full"
          >
            <option value="">Select Category</option>
            <option value="work">Work</option>
            <option value="personal">Personal</option>
            <option value="Study">Study</option>
            <option value="health">Health</option>
            <option value="other">Other</option>
          </select>
        </div>
        <div>
          <label htmlFor="task-priority" className="block mb-1">
            Priority:
          </label>
          <select
            id="task-priority"
            value={priority}
            onChange={(e) => setPriority(e.target.value)}
            className="border border-gray-300 rounded px-4 py-2 w-full"
          >
            <option value="">Select Priority</option>
            <option value="high">High</option>
            <option value="medium">Medium</option>
            <option value="low">Low</option>
          </select>
        </div>
        <button
          type="submit"
          className="bg-blue-500 md:w-auto text-white px-4 py-2 rounded-lg hover:bg-blue-700 w-full flex items-center justify-center"
        >
          <PlusCircle className="w-5 h-5 inline-block mr-2" />
          Add Task
        </button>
      </form>
    </div>
  );
}

export default TaskForm;
