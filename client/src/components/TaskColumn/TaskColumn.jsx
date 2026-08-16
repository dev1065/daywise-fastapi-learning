function TaskColumn({ tasks, changeStatus }) {
  return (
    <div>
      {tasks.map((task, index) => (
        <div key={task.id}>
          <span>{index + 1}. </span>
          <span>{task.name}</span>
          <input
            type="checkbox"
            checked={task.is_done}
            onChange={() => changeStatus(task.id)}
            disabled={task.is_done}
          />
        </div>
      ))}
    </div>
  );
}
export default TaskColumn;
