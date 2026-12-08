let catchTimeout;

function populateErrorNotification(errorNotificationMessage) {
    clearTimeout(catchTimeout);
    const errorNotificationText = document.querySelector("#error-notification");
    errorNotificationText.textContent = errorNotificationMessage;
    const errorNotificationDashboard = document.querySelector("#error-notification-slide-dashboard")
    errorNotificationDashboard.classList.replace("inactive", "active");
    const fadeOff = ()=>{
        errorNotificationDashboard.classList.replace("active", "inactive");
    }

    catchTimeout = setTimeout(fadeOff, 5000)
}

export {populateErrorNotification, catchTimeout}