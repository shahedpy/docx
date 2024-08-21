```html
<!DOCTYPE html>
<html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Document</title>
        <link href="https://cdnjs.cloudflare.com/ajax/libs/toastr.js/latest/toastr.min.css" rel="stylesheet"/>
    </head>
    <body>
        <script src="https://ajax.googleapis.com/ajax/libs/jquery/3.5.1/jquery.min.js"></script>
        <script src="https://cdnjs.cloudflare.com/ajax/libs/toastr.js/latest/toastr.min.js"></script>
        <script>
        $.ajax({
            url: 'https://jsonplaceholder.typicode.com/todos/',
            method: 'GET',
            success: function(response) {
                toastr.success('Request was successful!', 'Success');
            },
            error: function(xhr, status, error) {
                toastr.error('Request failed: ' + xhr.statusText, 'Error');
            }
        });
        </script>
    </body>
</html>
```


```javascript
toastr.options = {
  "closeButton": true,
  "progressBar": true,
  "positionClass": "toast-top-right",
  "timeOut": "5000",
  "extendedTimeOut": "1000"
};
```

```html
<div id="toast" class="toast"></div>
```

```css
.toast {
  visibility: hidden;
  min-width: 250px;
  margin-left: -125px;
  background-color: #333;
  color: #fff;
  text-align: center;
  border-radius: 2px;
  padding: 16px;
  position: fixed;
  z-index: 1;
  left: 50%;
  bottom: 30px;
  font-size: 17px;
}

.toast.show {
  visibility: visible;
  animation: fadein 0.5s, fadeout 0.5s 2.5s;
}

@keyframes fadein {
  from {bottom: 0; opacity: 0;} 
  to {bottom: 30px; opacity: 1;}
}

@keyframes fadeout {
  from {bottom: 30px; opacity: 1;} 
  to {bottom: 0; opacity: 0;}
}
```

```javascript
function showToast(message) {
    var toast = document.getElementById("toast");
    toast.className = "show";
    toast.innerText = message;
    setTimeout(function(){ toast.className = toast.className.replace("show", ""); }, 3000);
}

$.ajax({
    url: 'your-endpoint-url',
    method: 'POST',
    data: yourData,
    success: function(response) {
        showToast('Request was successful!');
    },
    error: function(xhr, status, error) {
        showToast('Request failed: ' + xhr.statusText);
    }
});
```
