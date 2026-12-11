// TODO(TV4): context lưu user đang chọn (localStorage), danh sách user, hàm addUser()
import { createContext, useContext, useEffect, useState } from "react";
import { createUser, getUsers } from "./services/api.js";

const UserContext = createContext(null);
export const useUser = () => useContext(UserContext);

export function UserProvider({ children }) {
  return <UserContext.Provider value={null}>{children}</UserContext.Provider>;
}
