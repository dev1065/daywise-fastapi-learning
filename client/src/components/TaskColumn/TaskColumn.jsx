function TaskColumn({ tasks }) {
  return (
    <div>
      {tasks.map((task) => (
        <div key={task.id}>
          <span>{task.id}</span>
          <span>{task.name}</span>
          <input
            type="checkbox"
            checked={task.is_done}
            onClick={!task.is_done}
          />
        </div>
      ))}
    </div>
  );
}
export default TaskColumn;
