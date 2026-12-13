    // 換頁：網址 # 後面是頁面名稱
    import * as p0 from "./pages/login";
import * as p1 from "./pages/first-setup";
import * as p2 from "./pages/settings";
import * as p3 from "./pages/home";
import * as p4 from "./pages/photo-upload";
import * as p5 from "./pages/food-cards";
import * as p6 from "./pages/my-ingredients";
import * as p7 from "./pages/reminders";
import * as p8 from "./pages/recommend";
import * as p9 from "./pages/recipe";
import * as p10 from "./pages/buy-list";
import * as p11 from "./pages/shopping-list";

    const routes: Record<string, (root: HTMLElement) => void> = {
      "login": p0.render,
  "first-setup": p1.render,
  "settings": p2.render,
  "": p3.render,
  "photo-upload": p4.render,
  "food-cards": p5.render,
  "my-ingredients": p6.render,
  "reminders": p7.render,
  "recommend": p8.render,
  "recipe": p9.render,
  "buy-list": p10.render,
  "shopping-list": p11.render,
    };

    function go(): void {
      const root = document.getElementById("app")!;
      const name = location.hash.replace(/^#\/?/, "");
      (routes[name] ?? routes[""])(root);
    }

    window.addEventListener("hashchange", go);
    go();
