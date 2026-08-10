function TaskColumn({ tasks, changeStatus }) {
  return (
    <div>
      {tasks.map((task) => (
        <div key={task.id}>
          <span>{task.id}</span>
          <span>{task.name}</span>
          <input
            type="checkbox"
            checked={task.is_done}
            onChange={() => changeStatus(task.id)}
          />
        </div>
      ))}
    </div>
  );
}
export default TaskColumn;
