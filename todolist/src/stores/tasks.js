import { defineStore } from "pinia";
import axios from "axios";

const API = "http://localhost:8082";

export const useTasksStore = defineStore("tasks", {
  state: () => ({
    tasks: [],
    loading: false,
  }),
  actions: {
    async fetchTasks(uid, date = null) {
      let url = `${API}/tasks/${uid}`;
      if (date) url += `?date=${date}`;
      const res = await axios.get(url);
      console.log("Fetched tasks:", res.data);
      this.tasks = res.data.map((t) => ({
        id: t[0],
        name: t[1],
        status: t[2],
        category: t[3],
        task_date: t[4],
      }));
      console.log("Mapped tasks:", this.tasks);
    },
    async addTask(payload) {
      await axios.post(`${API}/tasks`, payload);
      await this.fetchTasks(payload.user_id, payload.task_date);
      return true;
    },
    async updateStatus(id, status, uid, date) {
      await axios.put(`${API}/tasks/status`, { id, status });
      await this.fetchTasks(uid, date);
      return true;
    },
    async deleteTask(id, uid, date) {
      await axios.delete(`${API}/tasks/${id}`);
      await this.fetchTasks(uid, date);
      return true;
    },
  },
});
