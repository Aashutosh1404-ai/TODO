import { createRouter, createWebHistory } from "vue-router";
import LoginPage from "../components/Login.vue";
import TodoPage from "../components/Todo.vue";
import DailyTask from "../components/DailyTask.vue";

const routes = [
  { path: "/", name: "LoginPage", component: LoginPage },
  { path: "/todo", name: "TodoPage", component: TodoPage },
  {
    path: "/daily/:category",
    name: "DailyTask",
    component: DailyTask,
    props: true,
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

// Navigation guard to protect /todo
router.beforeEach((to, from, next) => {
  const isAuthenticated = localStorage.getItem("isAuthenticated") === "true";

  console.log(
    isAuthenticated,
    "is Authenticatesd",
    localStorage.getItem("isAuthenticated"),
    localStorage.getItem("user_id"),
    localStorage.getItem("username")
  );

  if (to.path === "/todo" && !isAuthenticated) {
    next("/"); // redirect to login
  } else {
    next(); // allow navigation
  }
});

export default router;
