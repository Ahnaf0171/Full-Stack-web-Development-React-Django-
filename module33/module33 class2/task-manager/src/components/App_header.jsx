import React from "react";
import { CheckSquare } from "lucide-react";

function App_header() {
  return (
    <div className="flex items-center justify-between">
      <div className="flex items-center gap-2">
        <CheckSquare className="w-8 h-8 text-blue-500" />
        <h1 className="text-2xl font-bold text-gray-800">Task Flow</h1>
      </div>
      <p className="text-gray-600">Manage your tasks efficiently</p>
    </div>
  );
}

export default App_header;
