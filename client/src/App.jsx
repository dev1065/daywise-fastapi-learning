import { useState, useEffect } from "react";
import axios from "axios";
import TaskColumn from "./components/TaskColumn/TaskColumn";
function App() {
  const [tasks, setTasks] = useState([]);
  useEffect(() => {
    axios.get("http://127.0.0.1:8000/tasks").then((response) => {
      setTasks(response.data);
    });
  }, []);
  console.log(tasks);
  return (
    <>
      <h1>DayWise</h1>
      <p>Total Tasks: {tasks.length}</p>

      <TaskColumn tasks={tasks} />
    </>
  );
}
export default App;
