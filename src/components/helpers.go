package helpers

import (
	"encoding/json"
	"errors"
	"fmt"
	"log"
	"net/http"
	"strconv"
	"time"

	"github.com/user-dashboard/models"
)

func ParseJSON(body []byte, target interface{}) error {
	if err := json.Unmarshal(body, target); err != nil {
		return fmt.Errorf("failed to unmarshal JSON: %w", err)
	}
	return nil
}

func HandleError(w http.ResponseWriter, err error) {
	http.Error(w, err.Error(), http.StatusInternalServerError)
	log.Printf("error: %v\n", err)
}

func GetUserIDFromContext(r *http.Request) (uint, error) {
	userIDStr := r.Context().Value("userID")
	if userIDStr == nil {
		return 0, errors.New("user ID not found in context")
	}
	userID, ok := userIDStr.(uint)
	if !ok {
		return 0, errors.New("invalid user ID type")
	}
	return userID, nil
}

func GetPageAndLimitFromQuery(r *http.Request) (int, int, error) {
	pageStr := r.URL.Query().Get("page")
	limitStr := r.URL.Query().Get("limit")

	page, err := strconv.Atoi(pageStr)
	if err != nil {
		return 0, 0, fmt.Errorf("invalid page: %w", err)
	}

	limit, err := strconv.Atoi(limitStr)
	if err != nil {
		return 0, 0, fmt.Errorf("invalid limit: %w", err)
	}

	return page, limit, nil
}

func GetUserFromDatabase(userID uint) (*models.User, error) {
	// simulate a database query
	time.Sleep(100 * time.Millisecond)
	return &models.User{ID: userID, Email: fmt.Sprintf("user%d@example.com", userID)}, nil
}