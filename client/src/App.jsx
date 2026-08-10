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

  const changeStatus = (taskId) => {
    axios.patch(`http://127.0.0.1:8000/tasks/${taskId}`).then((response) => {
      setTasks((currentTasks) =>
        currentTasks.map((task) =>
          task.id === taskId ? { ...task, is_done: response.data } : task,
        ),
      );
    });
  };
  return (
    <>
      <h1>DayWise</h1>
      <p>Total Tasks: {tasks.length}</p>

      <TaskColumn tasks={tasks} changeStatus={changeStatus} />
    </>
  );
}
export default App;
