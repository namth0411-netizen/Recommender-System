// Context lưu user đang chọn (localStorage), danh sách user, hàm addUser() và refreshUsers()
import { createContext, useContext, useEffect, useState } from "react";
import { createUser, getUsers } from "./services/api.js";

const STORAGE_KEY = "mrs_selected_user_id";
const UserContext = createContext(null);

export const useUser = () => useContext(UserContext);

export function UserProvider({ children }) {
  const [users, setUsers] = useState([]);
  const [selectedUserId, setSelectedUserId] = useState(() => {
    const saved = localStorage.getItem(STORAGE_KEY);
    return saved ? Number(saved) : 1;
  });
  const [loadingUsers, setLoadingUsers] = useState(true);
  const [userError, setUserError] = useState("");

  async function refreshUsers() {
    try {
      setLoadingUsers(true);
      setUserError("");
      const list = await getUsers(100, 0);
      setUsers(list);
      if (list.length > 0 && !list.some((u) => u.user_id === selectedUserId)) {
        selectUser(list[0].user_id);
      }
    } catch (err) {
      setUserError(err.message || "Không tải được danh sách user");
    } finally {
      setLoadingUsers(false);
    }
  }

  useEffect(() => {
    refreshUsers();
  }, []);

  function selectUser(userId) {
    const id = Number(userId);
    setSelectedUserId(id);
    localStorage.setItem(STORAGE_KEY, String(id));
  }

  async function addUser() {
    const created = await createUser();
    setUsers((prev) => [...prev, created]);
    selectUser(created.user_id);
    return created;
  }

  const currentUser = users.find((u) => u.user_id === selectedUserId) || null;

  return (
    <UserContext.Provider
      value={{
        users,
        selectedUserId,
        currentUser,
        selectUser,
        addUser,
        refreshUsers,
        loadingUsers,
        userError,
      }}
    >
      {children}
    </UserContext.Provider>
  );
}
