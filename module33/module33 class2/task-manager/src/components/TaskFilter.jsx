import React from "react";

function TaskFilter({ currentFilter, onFilterChange, TaskCounts }) {
  return (
    <div className="flex justify-center gap-4 mt-6">
      <button
        className={`px-4 py-1 rounded-full font-medium border transition ${currentFilter === "all" ? "bg-blue-500 text-white" : "bg-white text-gray-700 hover:bg-gray-100"}`}
        onClick={() => onFilterChange("all")}
      >
        All ({TaskCounts.all})
      </button>
      <button
        className={`px-4 py-1 rounded-full font-medium border transition ${currentFilter === "completed" ? "bg-blue-500 text-white" : "bg-white text-gray-700 hover:bg-gray-100"}`}
        onClick={() => onFilterChange("completed")}
      >
        Completed ({TaskCounts.completed})
      </button>
      <button
        className={`px-4 py-1 rounded-full font-medium border transition ${currentFilter === "pending" ? "bg-blue-500 text-white" : "bg-white text-gray-700 hover:bg-gray-100"}`}
        onClick={() => onFilterChange("pending")}
      >
        Pending ({TaskCounts.pending})
      </button>
    </div>
  );
}

export default TaskFilter;
