
/* START HANDLE WITH HOVER AND CLICK ON SIDEBAR*/
function appearance(id, flag = false) {
    if (flag) {
        document.getElementById(id + "_page").style.display = "block";
        hover(id)
        return
    }
    document.getElementById(id + "_page").style.display = "none";
    unhover(id)
}

document.getElementById("home").onclick = function () {
    appearance("home", true);
    appearance("profile");
    appearance("history");
    appearance("setting");
    appearance("about_us");
    appearance("contact_us");
    document.getElementById("image_generator_page").style.display = "none";
    document.getElementById("music_generator_page").style.display = "none";
    window.digits_listen = false
}
document.getElementById("profile").onclick = function () {
    appearance("profile", true);
    appearance("home");
    appearance("history");
    appearance("setting");
    appearance("about_us");
    appearance("contact_us");
    document.getElementById("image_generator_page").style.display = "none";
    document.getElementById("music_generator_page").style.display = "none";
    window.digits_listen = false
}
document.getElementById("history").onclick = function () {
    appearance("history", true);
    appearance("profile");
    appearance("home");
    appearance("setting");
    appearance("about_us");
    appearance("contact_us");
    document.getElementById("image_generator_page").style.display = "none";
    document.getElementById("music_generator_page").style.display = "none";
    window.digits_listen = false
}
document.getElementById("setting").onclick = function () {
    appearance("setting", true);
    appearance("profile");
    appearance("history");
    appearance("home");
    appearance("about_us");
    appearance("contact_us");
    document.getElementById("image_generator_page").style.display = "none";
    document.getElementById("music_generator_page").style.display = "none";
    window.digits_listen = false
}
document.getElementById("about_us").onclick = function () {
    appearance("about_us", true);
    appearance("profile");
    appearance("history");
    appearance("setting");
    appearance("home");
    appearance("contact_us");
    document.getElementById("image_generator_page").style.display = "none";
    document.getElementById("music_generator_page").style.display = "none";
    window.digits_listen = false
}
document.getElementById("contact_us").onclick = function () {
    appearance("contact_us", true);
    appearance("profile");
    appearance("history");
    appearance("setting");
    appearance("about_us");
    appearance("home");
    document.getElementById("image_generator_page").style.display = "none";
    document.getElementById("music_generator_page").style.display = "none";
    window.digits_listen = false
}

function hover(id) {
    dis = String(window.getComputedStyle(document.getElementById(id + "_page")).display);
    console.log(id, dis)
    if (dis != "block") {
        document.getElementById(id).style.backgroundColor = "rgb(212, 212, 212)";
        document.getElementById(id + "_word").style.color = "black";
        document.getElementById(id + "_word").style.fontStyle = "oblique";
    }
}
function unhover(id) {
    dis = String(window.getComputedStyle(document.getElementById(id + "_page")).display);
    console.log(id, dis)
    if (dis != "block") {
        document.getElementById(id).style.backgroundColor = "transparent";
        document.getElementById(id + "_word").style.color = "aliceblue";
        document.getElementById(id + "_word").style.fontStyle = "normal";
    }
}

document.getElementById("home").onmouseover = function () {
    hover("home")
}

document.getElementById("home").onmouseout = function () {
    unhover("home")
}

document.getElementById("profile").onmouseover = function () {
    hover("profile")
}

document.getElementById("profile").onmouseout = function () {
    unhover("profile")
}

document.getElementById("history").onmouseover = function () {
    hover("history")

}

document.getElementById("history").onmouseout = function () {
    unhover("history")
}

document.getElementById("setting").onmouseover = function () {
    hover("setting")
    document.getElementById("setting_img").src = "../static/images/setting lm.png";

}

document.getElementById("setting").onmouseout = function () {
    unhover("setting")
}

document.getElementById("about_us").onmouseover = function () {
    hover("about_us")

}

document.getElementById("about_us").onmouseout = function () {
    unhover("about_us")
}

document.getElementById("contact_us").onmouseover = function () {
    hover("contact_us")

}

document.getElementById("contact_us").onmouseout = function () {
    unhover("contact_us")
}

// Modify size of pages when hover side bar

function modify_size_min(id) {
    document.getElementById(id + "_page").style.width = "85%";
    document.getElementById(id + "_page").style.left = "15%";

}
function modify_size_max(id) {
    document.getElementById(id + "_page").style.width = "95%";
    document.getElementById(id + "_page").style.left = "5%";
}

document.getElementById("menu_column").onmouseover = function () {
    modify_size_min("profile");
    modify_size_min("history");
    modify_size_min("setting");
    modify_size_min("about_us");
    modify_size_min("contact_us");
    modify_size_min("image_generator");
    modify_size_min("music_generator");
    document.getElementById("name_M").style.left = "56%";
    document.getElementById("name_I").style.left = "56%";
    document.getElementById("label_toggle").style.display = "block";

    list = document.getElementsByClassName("nav_bar");
    for (i = 0; i < list.length; i++) {
        list[i].style.width = "85%";
        list[i].style.left = "15%";
    }

}

document.getElementById("menu_column").onmouseout = function () {
    modify_size_max("profile");
    modify_size_max("history");
    modify_size_max("setting");
    modify_size_max("about_us");
    modify_size_max("contact_us");
    modify_size_max("image_generator");
    modify_size_max("music_generator");
    document.getElementById("name_M").style.left = "52%";
    document.getElementById("name_I").style.left = "52%";

    list = document.getElementsByClassName("nav_bar");
    for (i = 0; i < list.length; i++) {
        list[i].style.width = "95%";
        list[i].style.left = "5%";
    }
}




//Event to go to the image or music page
document.getElementById("image_generator").onclick = function () {
    document.getElementById("image_generator_page").style.display = "block";
    appearance("home");
    appearance("profile");
    appearance("history");
    appearance("setting");
    appearance("about_us");
    appearance("contact_us");
}

document.getElementById("music_generator").onclick = function () {
    document.getElementById("music_generator_page").style.display = "block";
    appearance("home");
    appearance("profile");
    appearance("history");
    appearance("setting");
    appearance("about_us");
    appearance("contact_us");
    document.getElementById("image_generator_page").style.display = "none";
}

// Back to home page from any page without sidebar
document.querySelectorAll('.back_to_home').forEach(button => {
    button.onclick = (event) => {
        hover("home");
        appearance("home", true);
        appearance("profile");
        appearance("history");
        appearance("setting");
        appearance("about_us");
        appearance("contact_us");
        document.getElementById("image_generator_page").style.display = "none";
        document.getElementById("music_generator_page").style.display = "none";
        window.digits_listen = false
    }
});


$(document).ready(function () {
    $('#searchI').submit(function (event) {
        event.preventDefault();
        var selectedCategory = $(this).find('button[type="submit"]').val();

        // Send an AJAX POST request to the Flask backend
        $.ajax({
            url: $(this).attr('action'),  // URL from form's action attribute
            type: 'POST',
            contentType: 'application/x-www-form-urlencoded',  // Form data encoding
            data: { Ibtn: selectedCategory },
            success: function (response) {
                $('#result_image').html('<img src="' + response.image + '" alt="Generated Image">');
            },
            error: function (xhr, status, error) {
                console.error('Error:', error);
            }
        });
    });
});

$(document).ready(function () {
    $('#searchM').submit(function (event) {
        event.preventDefault();
        var selectedCategory = $(this).find('button[type="submit"]').val();

        // Send an AJAX POST request to the Flask backend
        $.ajax({
            url: $(this).attr('action'),  // URL from form's action attribute
            type: 'POST',
            contentType: 'application/x-www-form-urlencoded',  // Form data encoding
            data: { Mbtn: selectedCategory },
            success: function (response) {
                $('#result_music').html('<p class="title"> ' + response.music + '</p>');
                window.digits_listen = true
            },
            error: function (xhr, status, error) {
                console.error('Error:', error);
            }
        });
    });
});

// Know keyboard button had pressed 
$(document).ready(function () {
    previous_key = NaN
    previous_time = 0
    tolerance_time = 300
    $(document).keydown(function (event) {
        if (window.digits_listen && event.key >= '0' && event.key <= '9') {
            console.log(event.type)
            event.preventDefault();  // Prevent the default behavior if needed
            var keyPressed = event.key;
            previous_key = keyPressed

            const timestamp = new Date().getTime();
            if (timestamp - previous_time > tolerance_time) {
                previous_time = timestamp

                // Send an AJAX POST request to the Flask backend
                $.ajax({
                    url: '/key_pressed',  // Flask route to handle key press
                    type: 'POST',
                    contentType: 'application/x-www-form-urlencoded',
                    data: { key: keyPressed },  // Send key pressed to Flask
                    success: function (response) {
                        document.getElementById("result_music").innerHTML = '<p class="title">You pressed ' + response.number + '</p>';
                        var audio = new Audio(response.url_wav + "?random=" + timestamp);  // Assume Flask returns an audio file URL
                        audio.load();
                        audio.play();
                        console.log("ok")

                    },
                    error: function (xhr, status, error) {
                        console.error('Error:', error);
                    }
                });
            }
        }
    });
})

// document.querySelectorAll(".label_toggle").forEach(element =>{
//     element.style.width = "90px";
//     element.style.height = "35px";
//     element.style.borderRadius = "20px";
//     element.style.borderStyle = "solid";
//     element.style.position = "relative";
//     element.style.backgroundColor = "whitesmoke";
//     element.style.display = "block";
//     element.style.position = "absolute";
//     element.style.top = "1%";
//     element.style.right = "1%";
//     element.style.boxShadow = "3px 3px 3px 3px rgb(207, 207, 207)";
// })

// document.querySelectorAll(".move").forEach(element =>{
//     element.style.position = "absolute";
//     element.style.margin = "2.5px";
//     element.borderRadius = "20px";
// })

document.querySelectorAll('.toggle').forEach(element => {
    element.addEventListener("change", function () {
        if (this.checked) {
            
            document.querySelectorAll(".label_toggle").forEach(element =>{
                element.style.backgroundColor = "black";
                element.style.borderColor = "white";
            })

            // document.querySelectorAll(".move:before").forEach(element =>{
            //     element.style.backgroundColor = "white";
            //     element.style.backgroundImage = 'url("../static/images/moon.png")';
            //     element.style.transform = "translateX(50px)";
            // })

            document.getElementById("home_page").style.backgroundColor = "rgb(20, 20, 20)";
            document.getElementById("profile_page").style.backgroundColor = "rgb(20, 20, 20)";
            document.getElementById("history_page").style.backgroundColor = "rgb(20, 20, 20)";
            document.getElementById("setting_page").style.backgroundColor = "rgb(20, 20, 20)";
            document.getElementById("about_us_page").style.backgroundColor = "rgb(20, 20, 20)";
            document.getElementById("contact_us_page").style.backgroundColor = "rgb(20, 20, 20)";
            document.getElementById("image_generator_page").style.backgroundColor = "rgb(20, 20, 20)";
            document.getElementById("music_generator_page").style.backgroundColor = "rgb(20, 20, 20)";
            document.getElementById("menu_column").style.backgroundColor = "black";
            document.querySelectorAll(".title").forEach(element =>{
                element.style.color = "white";
            })
            document.querySelectorAll(".header").forEach(element =>{
                element.style.backgroundColor = "rgb(20, 20, 20)";
            })
            document.querySelectorAll(".back_to_home").forEach(element =>{
                element.style.backgroundImage = 'url("../static/images/back DM.png")';
            })

            document.getElementById("home_img").src = "../static/images/home dm.png";
            document.getElementById("profile_img").src = "../static/images/user dm.png";
            document.getElementById("history_img").src = "../static/images/history dm.png";
            document.getElementById("setting_img").src = "../static/images/setting dm.png";
            document.getElementById("contact_us_img").src = "../static/images/contact dm.png";
            document.getElementById("about_us_img").src = "../static/images/about dm.png";


        } else {
            document.querySelectorAll(".label_toggle").forEach(element =>{
                element.style.backgroundColor = "whitesmoke";
                element.style.borderColor = "black";
            })
            document.querySelectorAll(".move").forEach(element =>{
                element.style.backgroundColor = '';
                element.style.backgroundImage = "";
                element.style.transform = "";
            })





            document.getElementById("home_page").style.backgroundColor = "rgb(212, 212, 212)";
            document.getElementById("profile_page").style.backgroundColor = "rgb(212, 212, 212)";
            document.getElementById("history_page").style.backgroundColor = "rgb(212, 212, 212)";
            document.getElementById("setting_page").style.backgroundColor = "rgb(212, 212, 212)";
            document.getElementById("about_us_page").style.backgroundColor = "rgb(212, 212, 212)";
            document.getElementById("contact_us_page").style.backgroundColor = "rgb(212, 212, 212)";
            document.getElementById("contact_us_page").style.backgroundColor = "rgb(212, 212, 212)";
            document.getElementById("image_generator_page").style.backgroundColor = "rgb(212, 212, 212)";
            document.getElementById("music_generator_page").style.backgroundColor = "rgb(212, 212, 212)";
            document.getElementById("menu_column").style.backgroundColor = "rgb(129, 129, 129)";
            document.querySelectorAll(".title").forEach(element =>{
                element.style.color = "black";
            })
            document.querySelectorAll(".header").forEach(element =>{
                element.style.backgroundColor = "rgb(212, 212, 212)";
            })
            document.querySelectorAll(".back_to_home").forEach(element =>{
                element.style.backgroundImage = 'url("../static/images/back LM.png")';
            })

            document.getElementById("home_img").src = "../static/images/home lm.png";
            document.getElementById("profile_img").src = "../static/images/user lm.png";
            document.getElementById("history_img").src = "../static/images/history lm.png";
            document.getElementById("setting_img").src = "../static/images/setting lm.png";
            document.getElementById("contact_us_img").src = "../static/images/contact lm.png";
            document.getElementById("about_us_img").src = "../static/images/about lm.png";

        }
    })
})
