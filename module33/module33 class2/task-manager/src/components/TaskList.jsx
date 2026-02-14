import { Clipboard } from "lucide-react";
import React from "react";
import TaskItem from "./TaskItem";

function TaskList({ tasks, handleDelete, handleToggleComplete }) {
  if (tasks.length === 0) {
    return (
      <div className="bg-white rounded shadow text-center p-8 mt-6">
        <Clipboard className="w-16 h-16 text-gray mx-auto"></Clipboard>
        <h1 className="mt-2 text-lg font-medium text-gray-500">No tasks yet</h1>
        <p className="mt-1 text-gray-500">Add a new task to get started!</p>
      </div>
    );
  }
  return (
    <div className="space-y-2 mt-6">
      {tasks.map((task) => (
        <TaskItem
          key={task.id}
          task={task}
          handleDelete={handleDelete}
          handleToggleComplete={handleToggleComplete}
        />
      ))}
    </div>
  );
}

export default TaskList;
