<template>
  <div class="min-h-screen bg-gray-100 flex justify-center p-6">
    <div class="w-full max-w-4xl bg-white rounded-3xl shadow-lg p-6">
      <div class="flex items-center justify-between mb-4">
        <h2 class="text-2xl font-bold">Daily Tasks</h2>
        <div class="text-gray-400">⋯</div>
      </div>

      <div class="flex gap-3 mb-6 overflow-x-auto pb-2">
        <div
          v-for="d in days"
          :key="d.day + d.date"
          @click="selectDate(d.fullDate)"
          class="flex-shrink-0 cursor-pointer text-center px-3 py-2 rounded-xl border"
          :class="
            isSameDate(d.fullDate, selectedDate)
              ? 'bg-blue-600 text-white border-blue-600'
              : 'text-gray-600 border-gray-200'
          "
        >
          <div class="text-xs">{{ d.day }}</div>
          <div class="font-semibold text-sm">{{ d.date }}</div>
        </div>
      </div>

      <h3 class="font-semibold mb-4">Upcoming Tasks</h3>

      <div
        v-for="(task, i) in tasksForSlot"
        :key="task.id"
        class="flex gap-4 mb-5 items-start"
      >
        <div class="w-16 text-sm text-gray-500 pt-1">Task {{ i + 1 }}</div>

        <div class="relative flex-1">
          <button
            @click.stop="deleteTask(task.id)"
            class="absolute right-3 top-6 px-4 py-2 rounded-xl bg-red-500 text-white text-sm hover:bg-red-600 shadow transition z-10"
          >
            Delete
          </button>

          <div
            :class="[
              'rounded-xl border p-4 pr-24 shadow-sm cursor-pointer hover:shadow-md transition',
              task.colorClass,
            ]"
            @click="toggleTaskStatus(task)"
          >
            <div class="text-xs text-gray-500 mb-1">{{ task.category }}</div>

            <div
              class="font-semibold"
              :class="{
                'line-through text-green-600': task.status === 'finished',
              }"
            >
              {{ task.name }}
            </div>

            <div class="text-xs text-gray-400 mt-2">
              Status:
              <span
                :class="
                  task.status === 'finished'
                    ? 'text-green-600 font-semibold'
                    : ''
                "
              >
                {{ task.status }}
              </span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { useTasksStore } from "../stores/tasks";

export default {
  name: "DailyTaskUI",
  props: {
    category: {
      type: String,
      default: null,
    },
  },
  data() {
    return {
      selectedDate: new Date(),
      days: [],
      loading: false,
      newTaskName: "",
      newTaskCategory: "Personal",
    };
  },
  computed: {
    filteredTasks() {
      const selected = this.formatDate(this.selectedDate);
      let tasks = this.store?.tasks || [];
      tasks = tasks.filter((t) => {
        const taskDate = this.formatDate(new Date(t.task_date));

        console.log(
          "taskDate:",
          JSON.stringify(taskDate),
          "selected:",
          JSON.stringify(selected),
          "equal:",
          taskDate === selected
        );

        return taskDate === selected;
      });
      console.log("Filtered Tasks:", tasks);
      if (this.category) {
        tasks = tasks.filter((t) => t.category === this.category);
      }

      return tasks.map((t) => ({
        ...t,
        colorClass:
          {
            Personal: "border-blue-300",
            Work: "border-teal-300",
            Health: "border-green-300",
            Social: "border-orange-300",
          }[t.category] || "border-gray-200",
      }));
    },
    tasksForSlot() {
      return this.filteredTasks;
    },
  },
  mounted() {
    this.store = useTasksStore();
    this.generateMonthDays();
    this.loadTasks();
  },
  methods: {
    formatDate(date) {
      const d = new Date(date);
      return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(
        2,
        "0"
      )}-${String(d.getDate()).padStart(2, "0")}`;
    },
    isSameDate(d1, d2) {
      //console.log(d1, d2);
      return (
        d1.getFullYear() === d2.getFullYear() &&
        d1.getMonth() === d2.getMonth() &&
        d1.getDate() === d2.getDate()
      );
    },
    generateMonthDays() {
      const today = new Date();
      const start = new Date(today);
      start.setDate(start.getDate() - 20);

      for (let i = 0; i <= 40; i++) {
        const d = new Date(start);
        d.setDate(start.getDate() + i);
        this.days.push({
          day: d.toLocaleDateString("en-US", { weekday: "short" }),
          date: d.getDate(),
          fullDate: d,
        });
      }
    },
    selectDate(date) {
      console.log(this.formatDate(date));
      this.selectedDate = date;
      this.store.fetchTasks(
        localStorage.getItem("user_id"),
        this.formatDate(date)
      );
    },
    async loadTasks() {
      const uid = localStorage.getItem("user_id");
      if (!uid) return;
      await this.store.fetchTasks(uid, this.formatDate(this.selectedDate));
    },
    async toggleTaskStatus(task) {
      const uid = localStorage.getItem("user_id");
      const newStatus = task.status === "finished" ? "To-Do" : "finished";
      const ok = await this.store.updateStatus(task.id, newStatus, uid);
      if (ok) task.status = newStatus;
    },
    async deleteTask(id) {
      const uid = localStorage.getItem("user_id");
      await this.store.deleteTask(id, uid, this.formatDate(this.selectedDate));
    },
  },
};
</script>
